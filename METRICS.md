# All metrics

These are the 154 types you can pick in the *Find Health Samples* action, with the names it uses (iOS 27.3). The ten in **bold** are in the shortcut already. [How to add one](README.md#metrics)

Only add what you actually have in Apple Health. A metric without any data stops the whole shortcut.

I use 50 of these myself. I haven't tried the others.

## Daily totals (58)

These can be added up. Turn on **Group by Day** and leave **Limit** off (`"total"` in `build.py`).

| Group | Metrics |
|---|---|
| Calories and macros | **Dietary Calories** · **Protein** · **Carbohydrates** · Sugar · **Fiber** · **Total Fat** · Saturated Fat · Monounsaturated Fat · Polyunsaturated Fat · Dietary Cholesterol |
| Drinks | Water · Caffeine · Number of Alcoholic Beverages |
| Minerals | Calcium · Chloride · Chromium · Copper · Iodine · Iron · Magnesium · Manganese · Molybdenum · Phosphorus · Potassium · Selenium · Sodium · Zinc |
| Vitamins | Biotin · Folate · Niacin · Pantothenic Acid · Riboflavin · Thiamin · Vitamin A · Vitamin B6 · Vitamin B12 · Vitamin C · Vitamin D · Vitamin E · Vitamin K |
| Activity | **Steps** · **Active Calories** · Resting Calories · Exercise Time · Move Time · Stand Time · Flights Climbed · Walking + Running Distance · Cycling Distance · Swimming Distance · Swimming Stroke Count · Snow Sports Distance · Wheelchair Distance · Wheelchair Push Count · Nike Fuel |
| Other | Insulin Delivery · Inhaler Usage · Number of Times Fallen |

## Single readings (96)

Don't add these up. Leave **Group by Day** off and set a **Limit** (`"single"` in `build.py`).

| Group | Metrics |
|---|---|
| Body | **Weight** · Height · Body Mass Index · Body Fat Percentage · Lean Body Mass · Waist Circumference · Body Temperature · Basal Body Temperature |
| Heart and circulation | Heart Rate · **Resting Heart Rate** · Walking Heart Rate Average · Heart Rate Variability · Heart Rate Recovery, 1 min · VO2 Max · Systolic Blood Pressure · Diastolic Blood Pressure · High Heart Rate · Low Heart Rate · Irregular Heart Rhythm · Atrial Fibrillation Burden · Peripheral Perfusion Index |
| Sleep and mind | **Sleep** · Sleep Wrist Temperature · Mindful Session |
| Breathing | Respiratory Rate · Oxygen Saturation · Forced Expiratory Volume, 1 sec · Forced Vital Capacity · Peak Expiratory Flow Rate |
| Walking and running | Walking Speed · Step Length · Walking Asymmetry · Walking Steadiness · Double Support Time · Stair Speed: Up · Stair Speed: Down · Six-Minute Walk · Running Speed · Running Power · Running Stride Length · Running Ground Contact Time · Running Vertical Oscillation |
| Other measurements | Blood Glucose · Blood Alcohol Content · Electrodermal Activity · Environmental Audio Exposure · Headphone Audio Exposure · UV Index · Underwater Depth · Water Temperature · Handwashing · Toothbrushing |
| Cycle and sexual health | Menstruation · Spotting · Cervical Mucus Quality · Ovulation Test Result · Sexual Activity |
| Symptoms | Abdominal Cramps · Acne · Appetite Changes · Bladder Incontinence · Bloating · Breast Pain · Chest Tightness or Pain · Chills · Constipation · Coughing · Diarrhea · Dizziness · Dry Skin · Fainting · Fatigue · Fever · Generalized Body Ache · Hair Loss · Headache · Heartburn · Hot Flashes · Loss of Smell · Loss of Taste · Lower Back Pain · Memory Lapse · Mood Changes · Nausea · Night Sweats · Pelvic Pain · Rapid Pounding or Fluttering Heartbeat · Runny Nose · Shortness of Breath · Sinus Congestion · Skipped Heartbeat · Sleep Changes · Sore Throat · Vaginal Dryness · Vomiting · Wheezing |

## Not available

Workouts, routes, ECGs and individual foods aren't in this list, so the shortcut can't export them.
