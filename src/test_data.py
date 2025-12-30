"""
Test data for ICD10 Classification evaluation.

Contains diverse example patient cases with expected outputs for RAGAS evaluation.
Expanded to cover multiple clinical domains for comprehensive testing.
"""

from typing import List, Tuple

# Each tuple contains (patient_data, expected_output)
# Covers: chronic disease, infectious disease, injury, mental health, neoplasm, pediatric
EVALUATION_EXAMPLES: List[Tuple[str, str]] = [
    # ==========================================================================
    # CASE 1: Complex Chronic Disease (Original - COVID + Sepsis)
    # ==========================================================================
    (
        "A patient is admitted following hospitalization for streptococcal sepsis with organ dysfunction due to pneumonia (streptococcal), noted to have developed following COVID-19 infection with associated viral pneumonia. Acute renal failure with tubular necrosis, type 1 diabetes mellitus, and chronic kidney disease stage 2 is documented by the provider. The patient will continue oral antibiotics for two weeks.",
        """### Primary Condition
- **Condition**: Streptococcal sepsis, unspecified
- **ICD-10-CM Code**: A40.9
- **Confidence**: High

### Secondary Conditions
1. **Condition**: COVID-19
   - **ICD-10-CM Code**: U07.1
   - **Confidence**: High
2. **Condition**: Pneumonia due to coronavirus disease 2019
   - **ICD-10-CM Code**: J12.82
   - **Confidence**: High
3. **Condition**: Pneumonia due to other streptococci
   - **ICD-10-CM Code**: J15.4
   - **Confidence**: High
4. **Condition**: Severe sepsis without septic shock
   - **ICD-10-CM Code**: R65.20
   - **Confidence**: High
5. **Condition**: Acute kidney failure with tubular necrosis
   - **ICD-10-CM Code**: N17.0
   - **Confidence**: High
6. **Condition**: Type 1 diabetes mellitus with diabetic chronic kidney disease
   - **ICD-10-CM Code**: E10.22
   - **Confidence**: High
7. **Condition**: Chronic kidney disease, stage 2
   - **ICD-10-CM Code**: N18.2
   - **Confidence**: High

### Clinical Reasoning
This patient experienced a COVID-19 infection that led to sepsis. Coding guidelines for COVID-19 require that sepsis guidelines be followed, with the systemic infection (streptococcal sepsis) listed first. Pneumonia associated with COVID-19 is coded to J12.82 following U07.1. Severe sepsis guidelines require associated organ failure to be stated by the provider with R65.2- following the sepsis code. Type 1 diabetics use insulin but do not require an additional insulin code.""",
    ),
    # ==========================================================================
    # CASE 2: Diabetes + CKD (Original - Manifestation Sequencing)
    # ==========================================================================
    (
        "A 67-year-old female patient is admitted to home health with a new diagnosis of chronic kidney disease stage 2. The patient also has a history of diabetes, hypertension and recently diagnosed anemia. The focus of care is the newly diagnosed kidney disease.",
        """### Primary Condition
- **Condition**: Type 2 diabetes mellitus with diabetic chronic kidney disease
- **ICD-10-CM Code**: E11.22
- **Confidence**: High

### Secondary Conditions
1. **Condition**: Hypertensive chronic kidney disease with stage 1-4 CKD
   - **ICD-10-CM Code**: I12.9
   - **Confidence**: High
2. **Condition**: Chronic kidney disease, stage 2
   - **ICD-10-CM Code**: N18.2
   - **Confidence**: High
3. **Condition**: Anemia in chronic kidney disease
   - **ICD-10-CM Code**: D63.1
   - **Confidence**: High

### Clinical Reasoning
Even though kidney disease is the main reason for admission, manifestation sequencing rules take precedence—the underlying etiology (diabetes) must be listed primary. ICD-10-CM assumes a relationship between diabetes and CKD. I12.9 precedes N18.2 per coding conventions. D63.1 is assigned because ICD-10-CM assumes a relationship between anemia and CKD.""",
    ),
    # ==========================================================================
    # CASE 3: Diabetes + Obesity (Original - Combination Codes)
    # ==========================================================================
    (
        "A newly diagnosed diabetic on an oral antidiabetic agent is admitted to home health for observation, assessment and teaching on diabetes. The history and physical notes that she is morbidly obese with a history of hypertension and chronic diastolic heart failure. Her BMI is documented as 56.",
        """### Primary Condition
- **Condition**: Type 2 diabetes mellitus without complications
- **ICD-10-CM Code**: E11.9
- **Confidence**: High

### Secondary Conditions
1. **Condition**: Morbid (severe) obesity due to excess calories
   - **ICD-10-CM Code**: E66.01
   - **Confidence**: High
2. **Condition**: Hypertensive heart disease with heart failure
   - **ICD-10-CM Code**: I11.0
   - **Confidence**: High
3. **Condition**: Chronic diastolic (congestive) heart failure
   - **ICD-10-CM Code**: I50.32
   - **Confidence**: High
4. **Condition**: Body mass index (BMI) 50.0-59.9, adult
   - **ICD-10-CM Code**: Z68.43
   - **Confidence**: High
5. **Condition**: Long term (current) use of oral hypoglycemic drugs
   - **ICD-10-CM Code**: Z79.84
   - **Confidence**: High

### Clinical Reasoning
Since diabetes type is not stated, default is Type 2. Morbid obesity should always be coded when documented per Q4 2018 Coding Clinic. Z79.84 is required per "use additional code" note at E11.-. ICD-10-CM assumes a relationship between hypertension and heart failure, requiring combination code I11.0.""",
    ),
    # ==========================================================================
    # CASE 4: Injury/Trauma Case (NEW)
    # ==========================================================================
    (
        "A 32-year-old male is brought to the emergency department after a motorcycle accident on a public highway. He sustained a displaced fracture of the shaft of right femur and a grade II laceration of the liver. The patient was the driver and was wearing a helmet. He has no significant past medical history.",
        """### Primary Condition
- **Condition**: Displaced fracture of shaft of right femur, initial encounter
- **ICD-10-CM Code**: S72.301A
- **Confidence**: High

### Secondary Conditions
1. **Condition**: Laceration of liver, moderate, initial encounter
   - **ICD-10-CM Code**: S36.115A
   - **Confidence**: High
2. **Condition**: Driver of motorcycle injured in collision, initial encounter
   - **ICD-10-CM Code**: V28.4XXA
   - **Confidence**: High
3. **Condition**: Motorcycle rider, traffic accident
   - **ICD-10-CM Code**: V28.9XXA
   - **Confidence**: Medium
4. **Condition**: Activity, motorcycle riding
   - **ICD-10-CM Code**: Y93.73
   - **Confidence**: High

### Clinical Reasoning
For trauma cases, the most severe injury (femur fracture) is sequenced first when treating multiple injuries per Section I.C.19. External cause codes explain mechanism of injury. The 7th character "A" indicates initial encounter for active treatment. Liver laceration grade II corresponds to moderate laceration code.""",
    ),
    # ==========================================================================
    # CASE 5: Mental Health Case (NEW)
    # ==========================================================================
    (
        "A 28-year-old female presents to the psychiatric unit with worsening major depressive disorder, recurrent, severe, with active suicidal ideation. She has a history of generalized anxiety disorder and is currently on sertraline. She reports difficulty sleeping and has lost 15 pounds over the past month.",
        """### Primary Condition
- **Condition**: Major depressive disorder, recurrent, severe without psychotic features
- **ICD-10-CM Code**: F33.2
- **Confidence**: High

### Secondary Conditions
1. **Condition**: Suicidal ideation
   - **ICD-10-CM Code**: R45.851
   - **Confidence**: High
2. **Condition**: Generalized anxiety disorder
   - **ICD-10-CM Code**: F41.1
   - **Confidence**: High
3. **Condition**: Insomnia, unspecified
   - **ICD-10-CM Code**: G47.00
   - **Confidence**: Medium
4. **Condition**: Abnormal weight loss
   - **ICD-10-CM Code**: R63.4
   - **Confidence**: High
5. **Condition**: Long term (current) use of antidepressants
   - **ICD-10-CM Code**: Z79.899
   - **Confidence**: High

### Clinical Reasoning
Major depressive disorder is the primary reason for the psychiatric admission. Suicidal ideation should always be coded separately as it affects level of care. Generalized anxiety disorder is a comorbid condition affecting treatment. Sleep disturbance and weight loss are symptoms being actively addressed. Z79.899 documents ongoing antidepressant therapy.""",
    ),
    # ==========================================================================
    # CASE 6: Neoplasm Case (NEW)
    # ==========================================================================
    (
        "A 58-year-old male is admitted for chemotherapy for metastatic adenocarcinoma of the descending colon with liver metastases. He completed his second cycle of FOLFOX regimen. He has a colostomy from previous surgery. He also has type 2 diabetes controlled with metformin.",
        """### Primary Condition
- **Condition**: Encounter for antineoplastic chemotherapy
- **ICD-10-CM Code**: Z51.11
- **Confidence**: High

### Secondary Conditions
1. **Condition**: Malignant neoplasm of descending colon
   - **ICD-10-CM Code**: C18.6
   - **Confidence**: High
2. **Condition**: Secondary malignant neoplasm of liver
   - **ICD-10-CM Code**: C78.7
   - **Confidence**: High
3. **Condition**: Colostomy status
   - **ICD-10-CM Code**: Z93.3
   - **Confidence**: High
4. **Condition**: Type 2 diabetes mellitus without complications
   - **ICD-10-CM Code**: E11.9
   - **Confidence**: High
5. **Condition**: Long term (current) use of oral hypoglycemic drugs
   - **ICD-10-CM Code**: Z79.84
   - **Confidence**: High

### Clinical Reasoning
When the encounter is primarily for chemotherapy, Z51.11 is sequenced first per Section I.C.2. The primary malignancy (colon cancer C18.6) and metastatic site (liver C78.7) follow. Colostomy status is relevant to current care. Diabetes and medication status are coded as they may affect chemotherapy dosing and monitoring.""",
    ),
    # ==========================================================================
    # CASE 7: Pediatric Case (NEW)
    # ==========================================================================
    (
        "A 6-year-old boy is brought to the pediatric clinic with symptoms of attention-deficit hyperactivity disorder (ADHD), predominantly inattentive type. He also has a speech articulation disorder and mild persistent asthma. His immunizations are up to date.",
        """### Primary Condition
- **Condition**: Attention-deficit hyperactivity disorder, predominantly inattentive type
- **ICD-10-CM Code**: F90.0
- **Confidence**: High

### Secondary Conditions
1. **Condition**: Speech articulation disorder
   - **ICD-10-CM Code**: F80.0
   - **Confidence**: High
2. **Condition**: Mild persistent asthma, uncomplicated
   - **ICD-10-CM Code**: J45.30
   - **Confidence**: High

### Clinical Reasoning
ADHD is the focus of the encounter and is coded as primary. The predominantly inattentive type maps to F90.0. Speech articulation disorder (F80.0) is a developmental disorder affecting the child's functioning. Asthma is coded to J45.30 for mild persistent without acute exacerbation. Immunization status is not coded as no service was provided.""",
    ),
]


def get_test_questions() -> List[str]:
    """Get list of test questions from evaluation examples."""
    return [example[0] for example in EVALUATION_EXAMPLES]


def get_ground_truths() -> List[str]:
    """Get list of ground truth answers from evaluation examples."""
    return [example[1] for example in EVALUATION_EXAMPLES]


def get_example_by_category(category: str) -> Tuple[str, str]:
    """
    Get a specific example by category.
    
    Args:
        category: One of 'chronic', 'diabetes', 'obesity', 'injury', 'mental_health', 'neoplasm', 'pediatric'
    
    Returns:
        Tuple of (patient_data, expected_output)
    """
    category_map = {
        "chronic": 0,
        "diabetes": 1,
        "obesity": 2,
        "injury": 3,
        "mental_health": 4,
        "neoplasm": 5,
        "pediatric": 6,
    }
    idx = category_map.get(category.lower(), 0)
    return EVALUATION_EXAMPLES[idx]
