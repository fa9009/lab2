"""
LabLens laboratory knowledge base.
Educational reference data only. The reporting laboratory's own interval and a
qualified clinician's interpretation always take precedence.
"""
from __future__ import annotations

# Each item has a suggested adult interval only where a broadly useful
# orientation can be offered. These are not universal clinical cut-offs.
# For context-sensitive tests, default_low/default_high are None and users
# should enter the interval printed on their own report.
LAB_TESTS = {
    "HbA1c": dict(category="Diabetes & Metabolic", full_name="Glycated hemoglobin (HbA1c)", ar_name="السكر التراكمي",
                  unit="%", default_low=4.0, default_high=5.6,
                  explanation="Estimates average blood glucose over roughly the previous 2–3 months. Common diagnostic categories are interpreted by clinicians using validated criteria and confirmation when appropriate.",
                  ar_explanation="يعطي تقديراً لمتوسط سكر الدم خلال نحو شهرين إلى ثلاثة أشهر. تُفسَّر الحدود التشخيصية وفق المعايير الطبية وقد تتطلب تأكيداً.",
                  context="Can be affected by anemia, hemoglobin variants, pregnancy, kidney disease and altered red-cell turnover."),
    "Fasting glucose": dict(category="Diabetes & Metabolic", full_name="Fasting plasma glucose",
                            ar_name="سكر الدم الصائم", unit="mg/dL", default_low=70, default_high=99,
                            explanation="Measures blood glucose after fasting, commonly for at least 8 hours. A single result is not enough to diagnose diabetes.",
                            ar_explanation="يقيس سكر الدم بعد الصيام، غالباً لمدة 8 ساعات على الأقل. لا تكفي نتيجة واحدة وحدها للتشخيص.",
                            context="Fasting duration, acute illness, medicines and pregnancy affect interpretation."),
    "Random glucose": dict(category="Diabetes & Metabolic", full_name="Random blood glucose",
                           ar_name="سكر الدم العشوائي", unit="mg/dL", default_low=None, default_high=None,
                           explanation="Measures glucose at any time, regardless of meals. Interpretation depends on symptoms, timing and clinical context.",
                           ar_explanation="يقيس السكر في أي وقت بغض النظر عن الوجبات، ويعتمد تفسيره على الأعراض والتوقيت والسياق الصحي.",
                           context="No single general 'normal' interval applies to every random sample."),
    "Estimated average glucose": dict(category="Diabetes & Metabolic", full_name="Estimated average glucose (eAG)",
                                      ar_name="متوسط السكر التقديري", unit="mg/dL", default_low=None, default_high=None,
                                      explanation="A calculated estimate derived from HbA1c; it is not a separate direct glucose measurement.",
                                      ar_explanation="قيمة محسوبة من السكر التراكمي وليست قياساً مستقلاً للسكر.",
                                      context="Use the HbA1c result and the laboratory's reported conversion."),
    "Insulin": dict(category="Diabetes & Metabolic", full_name="Insulin", ar_name="الإنسولين", unit="µIU/mL",
                    default_low=None, default_high=None,
                    explanation="Measures a hormone involved in blood-glucose regulation.",
                    ar_explanation="يقيس هرموناً يساعد على تنظيم مستوى السكر في الدم.",
                    context="Fasting status, assay method and simultaneous glucose are important; no universal interval is used here."),
    "Hemoglobin": dict(category="Blood Count & Iron", full_name="Hemoglobin (Hb)", ar_name="الهيموغلوبين", unit="g/dL",
                       default_low=12.0, default_high=16.0,
                       explanation="The oxygen-carrying protein in red blood cells.",
                       ar_explanation="بروتين في خلايا الدم الحمراء ينقل الأكسجين.",
                       context="Ranges vary with age, sex, pregnancy, altitude and the laboratory."),
    "RBC": dict(category="Blood Count & Iron", full_name="Red blood cell count", ar_name="عدد كريات الدم الحمراء",
                unit="×10⁶/µL", default_low=None, default_high=None,
                explanation="Counts red blood cells, which carry oxygen.",
                ar_explanation="يقيس عدد خلايا الدم الحمراء التي تنقل الأكسجين.",
                context="Intervals vary by age, sex, pregnancy and analyzer; use the report interval."),
    "WBC": dict(category="Blood Count & Iron", full_name="White blood cell count", ar_name="عدد كريات الدم البيضاء",
                unit="×10³/µL", default_low=4.0, default_high=11.0,
                explanation="Counts white blood cells involved in immune defense.",
                ar_explanation="يقيس خلايا الدم البيضاء المشاركة في الدفاع المناعي.",
                context="Infection, medicines, stress and many other factors can affect the count."),
    "Platelets": dict(category="Blood Count & Iron", full_name="Platelet count", ar_name="عدد الصفائح الدموية",
                      unit="×10³/µL", default_low=150, default_high=450,
                      explanation="Counts blood components that help form clots.",
                      ar_explanation="يقيس مكونات الدم التي تساعد على تكوين الجلطات وإيقاف النزيف.",
                      context="Trends, symptoms, medicines and lab method matter."),
    "PCV": dict(category="Blood Count & Iron", full_name="Packed cell volume (HCT)", ar_name="حجم الخلايا المرصوصة",
                unit="%", default_low=None, default_high=None,
                explanation="Measures the proportion of blood made up of red blood cells.",
                ar_explanation="يقيس نسبة حجم خلايا الدم الحمراء من حجم الدم.",
                context="Ranges vary substantially with age and sex; use the laboratory's own interval."),
    "Neutrophils": dict(category="Blood Count & Iron", full_name="Neutrophils", ar_name="العدلات", unit="%",
                        default_low=None, default_high=None,
                        explanation="A type of white blood cell involved in immune defense.",
                        ar_explanation="نوع من خلايا الدم البيضاء يشارك في الدفاع المناعي.",
                        context="Percentage and absolute count are different; use the laboratory's own interval."),
    "Lymphocytes": dict(category="Blood Count & Iron", full_name="Lymphocytes", ar_name="الخلايا اللمفاوية", unit="%",
                        default_low=None, default_high=None,
                        explanation="White blood cells involved in immune responses.",
                        ar_explanation="خلايا دم بيضاء تشارك في الاستجابة المناعية.",
                        context="Percentage and absolute count are different; use the laboratory's own interval."),
    "Eosinophils": dict(category="Blood Count & Iron", full_name="Eosinophils", ar_name="الحمضات", unit="%",
                        default_low=None, default_high=None,
                        explanation="White blood cells involved in allergic and parasitic responses.",
                        ar_explanation="خلايا دم بيضاء تشارك في الاستجابات التحسسية والطفيليات.",
                        context="Percentage and absolute count are different; use the laboratory's own interval."),
    "Monocytes": dict(category="Blood Count & Iron", full_name="Monocytes", ar_name="الخلايا الوحيدة", unit="%",
                      default_low=None, default_high=None,
                      explanation="White blood cells involved in immune defense and cleanup.",
                      ar_explanation="خلايا دم بيضاء تشارك في الدفاع المناعي والتخلص من بقايا الخلايا.",
                      context="Percentage and absolute count are different; use the laboratory's own interval."),
    "MCV": dict(category="Blood Count & Iron", full_name="Mean corpuscular volume", ar_name="متوسط حجم الكرية",
                unit="fL", default_low=80, default_high=100,
                explanation="Describes the average size of red blood cells.",
                ar_explanation="يوضح متوسط حجم خلايا الدم الحمراء.",
                context="Interpreted with hemoglobin, RDW, iron, B12 and folate results."),
    "MCH": dict(category="Blood Count & Iron", full_name="Mean corpuscular hemoglobin",
                ar_name="متوسط هيموغلوبين الكرية", unit="pg", default_low=27, default_high=33,
                explanation="Estimates the average amount of hemoglobin in each red blood cell.",
                ar_explanation="يقدّر كمية الهيموغلوبين في كل خلية دم حمراء.",
                context="Interpret alongside the complete blood count."),
    "MCHC": dict(category="Blood Count & Iron", full_name="Mean corpuscular hemoglobin concentration",
                 ar_name="تركيز هيموغلوبين الكرية", unit="g/dL", default_low=32, default_high=36,
                 explanation="Estimates hemoglobin concentration inside red blood cells.",
                 ar_explanation="يقدّر تركيز الهيموغلوبين داخل خلايا الدم الحمراء.",
                 context="Use the laboratory's interval and the rest of the CBC."),
    "Ferritin": dict(category="Blood Count & Iron", full_name="Ferritin", ar_name="الفيريتين (مخزون الحديد)",
                     unit="ng/mL", default_low=None, default_high=None,
                     explanation="A protein that stores iron. A low value can support iron deficiency; inflammation and liver conditions can raise it.",
                     ar_explanation="بروتين يخزن الحديد. قد يدعم انخفاضه احتمال نقص الحديد، بينما قد يرفعه الالتهاب أو أمراض الكبد.",
                     context="Ranges vary by age, sex, pregnancy and inflammation. Interpret with CBC and iron studies."),
    "Vitamin B12": dict(category="Blood Count & Iron", full_name="Vitamin B12", ar_name="فيتامين ب12", unit="pg/mL",
                        default_low=None, default_high=None,
                        explanation="Vitamin needed for nerve function and healthy blood-cell production.",
                        ar_explanation="فيتامين ضروري لوظائف الأعصاب وتكوين خلايا الدم السليمة.",
                        context="Borderline results may require additional tests and clinical context."),
    "Serum iron": dict(category="Blood Count & Iron", full_name="Serum iron", ar_name="حديد المصل", unit="µg/dL",
                       default_low=None, default_high=None,
                       explanation="Measures iron circulating in the blood at the time of sampling.",
                       ar_explanation="يقيس الحديد الموجود في الدم وقت أخذ العينة.",
                       context="Varies during the day and with meals; interpret with ferritin, transferrin/TIBC and CBC."),
    "TIBC": dict(category="Blood Count & Iron", full_name="Total iron-binding capacity",
                 ar_name="السعة الرابطة الكلية للحديد", unit="µg/dL", default_low=None, default_high=None,
                 explanation="Estimates the blood's capacity to bind and transport iron.",
                 ar_explanation="يقدّر قدرة الدم على الارتباط بالحديد ونقله.",
                 context="Interpret with serum iron, transferrin saturation and ferritin."),
    "Vitamin D": dict(category="Vitamins & Minerals", full_name="25-hydroxy vitamin D", ar_name="فيتامين د",
                      unit="ng/mL", default_low=None, default_high=None,
                      explanation="The usual blood test used to assess vitamin D status.",
                      ar_explanation="الفحص الشائع لتقييم مستوى فيتامين د في الدم.",
                      context="Thresholds vary among organizations and patient groups; follow the lab and clinician guidance."),
    "Vitamin B9 (Folate)": dict(category="Vitamins & Minerals", full_name="Folate", ar_name="الفولات (فيتامين ب9)",
                                unit="ng/mL", default_low=None, default_high=None,
                                explanation="A B vitamin needed for DNA synthesis and red blood cell production.",
                                ar_explanation="فيتامين ب ضروري لتكوين الحمض النووي وخلايا الدم الحمراء.",
                                context="Interpret with B12, CBC, diet and medication history."),
    "Sodium": dict(category="Electrolytes & Minerals", full_name="Sodium", ar_name="الصوديوم", unit="mmol/L",
                   default_low=135, default_high=145,
                   explanation="An electrolyte that helps regulate fluid balance and nerve and muscle function.",
                   ar_explanation="معدن كهربائي يساعد على توازن السوائل ووظائف الأعصاب والعضلات.",
                   context="Significant abnormalities can require prompt medical assessment; symptoms and speed of change matter."),
    "Potassium": dict(category="Electrolytes & Minerals", full_name="Potassium", ar_name="البوتاسيوم", unit="mmol/L",
                      default_low=3.5, default_high=5.1,
                      explanation="An electrolyte important for muscle and heart electrical activity.",
                      ar_explanation="معدن كهربائي مهم لعمل العضلات والنشاط الكهربائي للقلب.",
                      context="Unexpected results may be affected by sample hemolysis; marked abnormalities need prompt clinical review."),
    "Calcium": dict(category="Electrolytes & Minerals", full_name="Calcium", ar_name="الكالسيوم", unit="mg/dL",
                    default_low=8.5, default_high=10.5,
                    explanation="A mineral important for bones, muscles and nerve signaling.",
                    ar_explanation="معدن مهم للعظام والعضلات ونقل الإشارات العصبية.",
                    context="Albumin and ionized calcium can affect interpretation."),
    "Magnesium": dict(category="Electrolytes & Minerals", full_name="Magnesium", ar_name="المغنيسيوم", unit="mg/dL",
                      default_low=None, default_high=None,
                      explanation="An electrolyte involved in muscle, nerve and energy functions.",
                      ar_explanation="معدن يشارك في وظائف العضلات والأعصاب وإنتاج الطاقة.",
                      context="Use the laboratory-specific interval and consider kidney function."),
    "Creatinine": dict(category="Kidney", full_name="Creatinine", ar_name="الكرياتينين", unit="mg/dL", default_low=None,
                       default_high=None,
                       explanation="A waste product used with other information to assess kidney filtration.",
                       ar_explanation="فضلات ينتجها الجسم وتُستخدم مع معلومات أخرى لتقييم ترشيح الكلى.",
                       context="Depends on muscle mass, age, sex, hydration and medicines; eGFR is often more informative."),
    "eGFR": dict(category="Kidney", full_name="Estimated glomerular filtration rate",
                 ar_name="معدل الترشيح الكبيبي التقديري", unit="mL/min/1.73m²", default_low=None, default_high=None,
                 explanation="An estimate of how well the kidneys filter blood, calculated from creatinine and other factors.",
                 ar_explanation="تقدير لمدى كفاءة الكلى في ترشيح الدم، ويُحسب من الكرياتينين وعوامل أخرى.",
                 context="A single result does not establish chronic kidney disease; persistence and urine findings matter."),
    "BUN": dict(category="Kidney", full_name="Blood urea nitrogen", ar_name="نيتروجين يوريا الدم", unit="mg/dL",
                default_low=7, default_high=20,
                explanation="Measures nitrogen in urea, a waste product processed by the kidneys.",
                ar_explanation="يقيس النيتروجين في اليوريا، وهي فضلات يتعامل معها الجسم والكلى.",
                context="Hydration, protein intake, bleeding and liver function can affect it."),
    "Uric acid": dict(category="Kidney", full_name="Uric acid", ar_name="حمض اليوريك", unit="mg/dL", default_low=None,
                      default_high=None, explanation="A waste product formed when the body breaks down purines.",
                      ar_explanation="مادة تنتج عند تكسير البيورينات في الجسم.",
                      context="Intervals vary by sex and lab; a result alone does not diagnose gout."),
    "Total cholesterol": dict(category="Lipids", full_name="Total cholesterol", ar_name="الكوليسترول الكلي",
                              unit="mg/dL", default_low=None, default_high=200,
                              explanation="Measures the total amount of cholesterol carried in the blood.",
                              ar_explanation="يقيس إجمالي الكوليسترول الموجود في الدم.",
                              context="Cardiovascular risk is assessed using a full lipid profile and personal risk factors."),
    "LDL": dict(category="Lipids", full_name="Low-density lipoprotein cholesterol", ar_name="الكوليسترول الضار LDL",
                unit="mg/dL", default_low=None, default_high=None,
                explanation="Often called 'bad cholesterol'; treatment goals depend on overall cardiovascular risk.",
                ar_explanation="يُسمى غالباً الكوليسترول الضار، وتعتمد الأهداف على خطورة القلب والأوعية الدموية.",
                context="There is no single target suitable for everyone."),
    "HDL": dict(category="Lipids", full_name="High-density lipoprotein cholesterol", ar_name="الكوليسترول النافع HDL",
                unit="mg/dL", default_low=None, default_high=None,
                explanation="A lipoprotein involved in transporting cholesterol; it is one part of cardiovascular risk assessment.",
                ar_explanation="نوع من البروتينات الدهنية يشارك في نقل الكوليسترول ويُستخدم ضمن تقييم مخاطر القلب.",
                context="Interpret with LDL, triglycerides and overall risk; a higher value is not a guarantee of protection."),
    "Triglycerides": dict(category="Lipids", full_name="Triglycerides", ar_name="الدهون الثلاثية", unit="mg/dL",
                          default_low=None, default_high=150,
                          explanation="A type of fat in the blood used for energy storage.",
                          ar_explanation="نوع من الدهون في الدم يُستخدم لتخزين الطاقة.",
                          context="Fasting status and recent food/alcohol intake can affect the result."),
    "Non-HDL cholesterol": dict(category="Lipids", full_name="Non-HDL cholesterol", ar_name="الكوليسترول غير HDL",
                                unit="mg/dL", default_low=None, default_high=None,
                                explanation="Total cholesterol minus HDL; includes several cholesterol-carrying particles.",
                                ar_explanation="الكوليسترول الكلي ناقص HDL، ويشمل عدة أنواع من الجسيمات الناقلة للكوليسترول.",
                                context="Targets depend on cardiovascular risk and clinician guidance."),
    "ALT": dict(category="Liver", full_name="Alanine aminotransferase", ar_name="إنزيم ALT", unit="U/L",
                default_low=None, default_high=None,
                explanation="An enzyme found mainly in liver cells; elevated levels can have several causes.",
                ar_explanation="إنزيم يوجد بشكل أساسي في خلايا الكبد وقد يرتفع لأسباب متعددة.",
                context="Intervals vary by lab, sex and method; interpret with other liver tests and history."),
    "AST": dict(category="Liver", full_name="Aspartate aminotransferase", ar_name="إنزيم AST", unit="U/L",
                default_low=None, default_high=None,
                explanation="An enzyme found in liver and other tissues, including muscle.",
                ar_explanation="إنزيم يوجد في الكبد وأنسجة أخرى مثل العضلات.",
                context="Exercise, muscle injury and liver conditions can affect it."),
    "ALP": dict(category="Liver", full_name="Alkaline phosphatase", ar_name="الفوسفاتاز القلوي", unit="U/L",
                default_low=None, default_high=None,
                explanation="An enzyme associated mainly with liver/bile ducts and bone.",
                ar_explanation="إنزيم يرتبط بشكل أساسي بالكبد والقنوات الصفراوية والعظام.",
                context="Age, growth, pregnancy and source of elevation matter."),
    "Bilirubin": dict(category="Liver", full_name="Total bilirubin", ar_name="البيليروبين الكلي", unit="mg/dL",
                      default_low=None, default_high=None,
                      explanation="A yellow pigment formed during normal red blood cell breakdown and processed by the liver.",
                      ar_explanation="صبغة صفراء تنتج من تكسّر خلايا الدم الحمراء ويتعامل معها الكبد.",
                      context="Direct/indirect fractions and symptoms such as jaundice are important."),
    "Albumin": dict(category="Liver & Protein", full_name="Albumin", ar_name="الألبومين", unit="g/dL", default_low=3.5,
                    default_high=5.0,
                    explanation="A major blood protein made by the liver; it helps maintain fluid balance.",
                    ar_explanation="بروتين رئيسي يصنعه الكبد ويساعد على توازن السوائل.",
                    context="Can be influenced by inflammation, nutrition, kidney loss and hydration."),
    "TSH": dict(category="Thyroid", full_name="Thyroid-stimulating hormone", ar_name="الهرمون المحفز للغدة الدرقية TSH",
                unit="mIU/L", default_low=None, default_high=None,
                explanation="A pituitary hormone used with thyroid hormones to assess thyroid function.",
                ar_explanation="هرمون من الغدة النخامية يُفسر مع هرمونات الغدة الدرقية لتقييم وظيفتها.",
                context="Intervals vary with age, pregnancy, medicines and lab method."),
    "Free T4": dict(category="Thyroid", full_name="Free thyroxine (FT4)", ar_name="الثيروكسين الحر FT4", unit="ng/dL",
                    default_low=None, default_high=None,
                    explanation="Measures the unbound portion of a main thyroid hormone.",
                    ar_explanation="يقيس الجزء الحر من أحد هرمونات الغدة الدرقية الرئيسية.",
                    context="Interpret together with TSH and clinical context."),
    "Free T3": dict(category="Thyroid", full_name="Free triiodothyronine (FT3)", ar_name="ثلاثي يودوثيرونين الحر FT3",
                    unit="pg/mL", default_low=None, default_high=None,
                    explanation="Measures the unbound portion of the active thyroid hormone T3.",
                    ar_explanation="يقيس الجزء الحر من هرمون الغدة الدرقية النشط T3.",
                    context="Not always needed; interpret with TSH, FT4 and symptoms."),
    "CRP": dict(category="Inflammation", full_name="C-reactive protein", ar_name="البروتين المتفاعل C", unit="mg/L",
                default_low=None, default_high=None,
                explanation="A marker that can rise with inflammation; it does not identify the cause by itself.",
                ar_explanation="مؤشر قد يرتفع مع الالتهاب لكنه لا يحدد السبب بمفرده.",
                context="Standard CRP and high-sensitivity CRP have different uses and reference ranges."),
    "ESR": dict(category="Inflammation", full_name="Erythrocyte sedimentation rate", ar_name="سرعة ترسيب الدم",
                unit="mm/hr", default_low=None, default_high=None,
                explanation="A nonspecific measure that can be elevated in many inflammatory and other conditions.",
                ar_explanation="قياس غير محدد قد يرتفع في حالات التهابية وأسباب أخرى.",
                context="Age, sex, anemia and pregnancy can influence results."),
    "PT": dict(category="Coagulation", full_name="Prothrombin time", ar_name="زمن البروثرومبين", unit="seconds",
               default_low=None, default_high=None, explanation="Measures one part of the blood-clotting process.",
               ar_explanation="يقيس جزءاً من عملية تخثر الدم.",
               context="Lab methods vary; interpret with INR, medicines and reason for testing."),
    "INR": dict(category="Coagulation", full_name="International normalized ratio",
                ar_name="النسبة المعيارية الدولية INR", unit="ratio", default_low=None, default_high=None,
                explanation="A standardized calculation based on prothrombin time.",
                ar_explanation="قيمة معيارية محسوبة اعتماداً على زمن البروثرومبين.",
                context="Targets differ greatly for people taking anticoagulants; never change a dose based on this app."),
    "aPTT": dict(category="Coagulation", full_name="Activated partial thromboplastin time",
                 ar_name="زمن الثرومبوبلاستين الجزئي المنشط", unit="seconds", default_low=None, default_high=None,
                 explanation="Measures another part of the blood-clotting process.",
                 ar_explanation="يقيس جزءاً آخر من عملية تخثر الدم.",
                 context="Interpret with medication history and the laboratory's interval."),
    "Urine protein": dict(category="Urinalysis", full_name="Urine protein", ar_name="بروتين البول",
                          unit="mg/dL or lab scale", default_low=None, default_high=None,
                          explanation="Checks for protein in urine; persistent protein can be a sign of kidney concerns.",
                          ar_explanation="يفحص وجود البروتين في البول، وقد يشير استمراره إلى مشكلة كلوية.",
                          context="Dipstick and urine albumin-to-creatinine ratio are not interchangeable."),
    "Urine glucose": dict(category="Urinalysis", full_name="Urine glucose", ar_name="سكر البول", unit="lab scale",
                          default_low=None, default_high=None,
                          explanation="Checks whether glucose is present in urine.",
                          ar_explanation="يفحص وجود السكر في البول.",
                          context="Blood glucose, pregnancy and some medicines can affect results."),
    "Urine specific gravity": dict(category="Urinalysis", full_name="Urine specific gravity",
                                   ar_name="الكثافة النوعية للبول", unit="ratio", default_low=None, default_high=None,
                                   explanation="Provides information about how concentrated or dilute urine is.",
                                   ar_explanation="يعطي فكرة عن مدى تركيز البول أو تخفيفه.",
                                   context="Hydration and kidney concentrating ability affect this result."),
    "Urine pH": dict(category="Urinalysis", full_name="Urine pH", ar_name="درجة حموضة البول", unit="pH",
                     default_low=None, default_high=None, explanation="Measures how acidic or alkaline urine is.",
                     ar_explanation="يقيس مدى حموضة البول أو قلويته.",
                     context="Diet, medicines, infection and sample handling can affect it."),
}
# Alias for compatibility with earlier versions.
MARKERS = LAB_TESTS

SAMPLE_PATIENTS = {
    "Sample A": {"HbA1c": 5.4, "Hemoglobin": 13.2, "Vitamin D": 28},
    "Sample B": {"HbA1c": 6.1, "Ferritin": 18, "TSH": 3.1},
    "Sample C": {"WBC": 12.2, "Platelets": 260, "Creatinine": 0.9},
}

JARGON_DICTIONARY = {
    "Reference range": (
        "The interval commonly seen in a defined healthy population. Your lab's range is the one to compare with.",
        "النطاق المرجعي هو المجال الشائع لدى مجموعة محددة، ويُقارن بنتيجة المختبر نفسه."),
    "Hemolyzed sample": (
        "Red blood cells broke during or after collection, which can distort some results. The lab may request a repeat sample.",
        "تحللت بعض خلايا الدم أثناء أو بعد سحب العينة، وقد يؤثر ذلك في بعض النتائج ويستلزم إعادة الفحص."),
    "MCV": ("Mean corpuscular volume: the average size of red blood cells.", "متوسط حجم كريات الدم الحمراء."),
    "Fasting": (
        "A period without food or caloric drinks before a test. Follow the exact instructions from your clinician or lab.",
        "فترة امتناع عن الطعام والمشروبات ذات السعرات قبل الفحص. اتبع تعليمات المختبر بدقة."),
    "eGFR": ("Estimated glomerular filtration rate: an estimate of kidney filtering function.",
             "معدل الترشيح الكبيبي التقديري: تقدير لوظيفة ترشيح الكلى."),
    "A1c": ("HbA1c estimates average blood glucose over about 2–3 months.",
            "السكر التراكمي يقدّر متوسط سكر الدم خلال نحو شهرين إلى ثلاثة أشهر."),
}

STATUS_LABELS = {
    "en": {"within": "Within entered range", "below": "Below entered range", "above": "Above entered range",
           "no_range": "Needs lab reference range"},
    "ar": {"within": "ضمن النطاق المُدخل", "below": "أقل من النطاق المُدخل", "above": "أعلى من النطاق المُدخل",
           "no_range": "يلزم إدخال نطاق المختبر"},
}


def evaluate_marker(marker_name: str, value: float, lang: str = "en", low=None, high=None):
    """Compare a value only with an explicit interval; never diagnose."""

    item = LAB_TESTS[marker_name]
    lo = low
    hi = high
    labels = STATUS_LABELS.get(lang, STATUS_LABELS["en"])

    if lo is None and hi is None:
        status = "no_range"
    elif lo is not None and value < lo:
        status = "below"
    elif hi is not None and value > hi:
        status = "above"
    else:
        status = "within"

    if status == "below":
        next_steps = (
            "النتيجة أقل من النطاق المُدخل. ناقشها مع مختص صحي لفهم الأسباب المحتملة والمتابعة المناسبة."
            if lang == "ar"
            else "Your result is below the entered range. Discuss possible explanations and appropriate follow-up with a qualified clinician."
        )

    elif status == "within":
        next_steps = (
            "النتيجة ضمن النطاق المُدخل. استمر في متابعة صحتك، وناقش أي أعراض أو مخاوف مع مختص صحي."
            if lang == "ar"
            else "Your result is within the entered range. Continue routine health monitoring and discuss any symptoms or concerns with a qualified clinician."
        )

    elif status == "above":
        next_steps = (
            "النتيجة أعلى من النطاق المُدخل. ناقشها مع مختص صحي لتقييم أهميتها وتحديد المتابعة المناسبة."
            if lang == "ar"
            else "Your result is above the entered range. Discuss its significance and appropriate follow-up with a qualified clinician."
        )

    else:
        next_steps = (
            "لا يمكن تصنيف النتيجة دون نطاق مرجعي مناسب. أدخل النطاق الموجود في تقرير المختبر وناقش النتيجة مع مختص صحي."
            if lang == "ar"
            else "This result cannot be classified without an appropriate reference range. Enter the interval from your laboratory report and discuss the result with a qualified clinician."
        )

    return {
        "key": status,
        "status": labels[status],
        "badge": labels[status],
        "meaning": item["ar_explanation"] if lang == "ar" else item["explanation"],
        "context": item["context"],
        "next_steps": next_steps,
        "when_doctor": (
            "اطلب تقييماً عاجلاً عند وجود أعراض شديدة أو تدهور سريع."
            if lang == "ar"
            else "Seek urgent care for severe symptoms or rapid deterioration."
        ),
        "doctor_questions": (
            [
                "هل هذه النتيجة مهمة بالنظر إلى تاريخي الصحي؟",
                "هل أحتاج إلى إعادة الفحص أو فحوصات مكملة؟"
            ]
            if lang == "ar"
            else [
                "What does this result mean in my health context?",
                "Should the test be repeated or followed by another test?"
            ]
        ),
        "low": lo,
        "high": hi,
        "unit": item["unit"],
    }
