"""Builds the "Health to Dropbox" shortcut from the list below.

You don't need this to use the shortcut. It's here so you can see exactly what the file contains, or build your own set of metrics.
Usage (macOS):
    python3 build.py unsigned.shortcut
    shortcuts sign --mode anyone --input unsigned.shortcut --output "Health to Dropbox.shortcut"

Names are the internal English names of the "Find Health Samples" action. They work on iPhones in any language.
A metric that has no data at all in Apple Health stops the whole shortcut, so only list what you really have."""
import plistlib, sys, uuid

PATH = "/health.txt"  # where the file goes in Dropbox
# name, mode, days to look back, maximum number of readings.
# "total" adds up everything per day. Only use it for things that can be added up. No limit there: it would count readings, not days.
METRICS = [
    ("Dietary Calories", "total", 30, None), ("Protein", "total", 30, None), ("Carbohydrates", "total", 30, None),
    ("Total Fat", "total", 30, None), ("Fiber", "total", 30, None), ("Steps", "total", 8, None), ("Active Calories", "total", 8, None),
    ("Weight", "single", 400, 30), ("Resting Heart Rate", "single", 60, 30), ("Sleep", "single", 3, 250),
]
HEADER = """Apple Health export, written by an iOS Shortcut. Every run overwrites this file.
Format: each block starts with @metric|content. The lists below it match line by line: date, value, unit (sleep: start, stage, end).
Always read the unit. Energy can be in kcal, kJ or J depending on the phone (1 kcal = 4184 J).
Daily totals: the oldest day is cut off, ignore it. Today is not over yet.
Steps and active calories add up all devices, so they can be too high if a phone and a watch or ring recorded the same activity.
Sleep: Awake and In Bed are not sleep. Count overlapping times only once.
Missing days were not recorded. They are not zero.
If the last line is not @END, the file is incomplete.
Updated: """

SLOT = "\ufffc"
actions = []


def new_id():
    return str(uuid.uuid4()).upper()


def add(name, **parameters):
    actions.append({"WFWorkflowActionIdentifier": "is.workflow.actions." + name, "WFWorkflowActionParameters": parameters})


def output(action_id, name, *details):
    return {"OutputUUID": action_id, "OutputName": name, "Type": "ActionOutput", **({"Aggrandizements": list(details)} if details else {})}


def prop(name):
    return {"Type": "WFPropertyVariableAggrandizement", "PropertyName": name}


def date_format(pattern):
    return {"Type": "WFDateFormatVariableAggrandizement", "WFDateFormatStyle": "Custom", "WFDateFormat": pattern}


def attach(value):
    return {"Value": value, "WFSerializationType": "WFTextTokenAttachment"}


def text(*parts):
    string, slots = "", {}
    for part in parts:
        if isinstance(part, dict):
            slots["{%d, 1}" % len(string)] = part
            part = SLOT
        string += part
    return {"WFSerializationType": "WFTextTokenString", "Value": {"string": string, "attachmentsByRange": slots}}


def condition(name, operator, values):
    return {"Bounded": True, "Operator": operator, "Property": name, "Removable": False, "Values": values}


def metric(name, mode, days, limit):
    """Three actions per metric: find it, turn it into text, add it to the Export variable. Delete all three to remove a metric."""
    found, block, total = new_id(), new_id(), mode == "total"
    options = {"WFHKSampleFilteringGroupBy": "Day", "WFHKSampleFilteringFillMissing": False} if total else \
              {"WFContentItemLimitEnabled": True, "WFContentItemLimitNumber": limit}
    add("filter.health.quantity", UUID=found, **options, WFContentItemSortProperty="Start Date", WFContentItemSortOrder="Latest First",
        WFContentItemFilter={"WFSerializationType": "WFContentPredicateTableTemplate", "Value": {
            "WFActionParameterFilterPrefix": 1, "WFContentPredicateBoundedDate": False, "WFActionParameterFilterTemplates": [
                condition("Type", 4, {"Enumeration": {"Value": name, "WFSerializationType": "WFStringSubstitutableState"}}),
                condition("Start Date", 1001, {"Number": str(days), "Unit": 16})]}})  # 1001 = is in the last, 16 = days
    samples = lambda *details: output(found, "Health Samples", *details)
    when = date_format("yyyy-MM-dd" if total else "yyyy-MM-dd HH:mm")
    content = f"daily totals, last {days} days" if total else f"single readings, last {days} days, latest {limit} at most"
    first, second, third = ("start", "stage", "end") if name == "Sleep" else ("date", "value", "unit")
    last = samples(prop("End Date"), when) if name == "Sleep" else samples(prop("Unit"))
    add("gettext", UUID=block, WFTextActionText=text(
        f"@{name}|{content}\n#{first}\n", samples(prop("Start Date"), when), f"\n#{second}\n", samples(prop("Value")), f"\n#{third}\n", last, "\n"))
    add("appendvariable", WFVariableName="Export", WFInput=attach(output(block, "Text")))


def save_to_dropbox(source):
    add("dropbox.savefile", UUID=new_id(), WFInput=attach(source), WFAskWhereToSave=False, WFSaveFileOverwrite=True, WFFileDestinationPath=PATH)


def build(target, save=save_to_dropbox):
    add("comment", WFCommentActionText="Writes Apple Health values to " + PATH + " in your Dropbox so an AI assistant can read them. It only reads "
        "Health and never changes it.\n\nEach metric is a block of three actions: Find Health Samples, Text, Add to Variable. If the shortcut "
        "stops because you have no data for a metric, delete its three actions. To add one, duplicate a block, change the type and the name after @, "
        "and point the variables in the new Text action to the new Find Health Samples action.")
    for entry in METRICS:
        metric(*entry)
    file = new_id()
    add("gettext", UUID=file, WFTextActionText=text(
        HEADER, {"Type": "CurrentDate", "Aggrandizements": [date_format("yyyy-MM-dd HH:mm")]}, "\n\n", {"Type": "Variable", "VariableName": "Export"}, "\n@END"))
    save(output(file, "Text"))
    workflow = {
        "WFWorkflowActions": actions, "WFWorkflowClientVersion": "4042.0.4", "WFWorkflowMinimumClientVersion": 900,
        "WFWorkflowMinimumClientVersionString": "900", "WFWorkflowImportQuestions": [], "WFWorkflowTypes": [],
        "WFWorkflowInputContentItemClasses": [], "WFWorkflowOutputContentItemClasses": [], "WFWorkflowHasShortcutInputVariables": False,
        "WFWorkflowIcon": {"WFWorkflowIconStartColor": 463140863, "WFWorkflowIconGlyphNumber": 59511}}
    with open(target, "wb") as handle:
        plistlib.dump(workflow, handle, fmt=plistlib.FMT_BINARY)
    print(len(METRICS), "metrics,", len(actions), "actions")


if __name__ == "__main__":
    build(sys.argv[1])
