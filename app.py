import streamlit as st

import pickle

import numpy as np

import pandas as pd

import shap

import matplotlib.pyplot as plt

import matplotlib



matplotlib.use("Agg")



# =====================================================

# LOAD MODEL

# =====================================================



model = pickle.load(

    open("attrition_model.pkl", "rb")

)



# =====================================================

# FEATURE NAMES

# =====================================================



FEATURE_NAMES = [



    "Engagement Score",

    "Tenure Months",

    "Stress Score",

    "Promotion Delay",

    "External Ratio",

    "Internal Position",

    "Salary Stagnation",

    "Engagement Trend",

    "Sentiment",

    "Performance",

    "Conflict Score"

]



# =====================================================

# MEAN VALUES

# =====================================================



MEAN_VALUES = {



    "engagement"         : 6.15,

    "tenure"             : 29,

    "stress"             : 5.0,

    "promotion"          : 6,

    "external_ratio"     : 1.0,

    "internal_position"  : 5,

    "salary_stagnation"  : 6,

    "trend"              : 5.0,

    "sentiment"          : 5.0,

    "performance"        : 5.0,

    "conflict"           : 4.2

}



# =====================================================

# PAGE CONFIG

# =====================================================



st.set_page_config(



    page_title="Employee Attrition Predictor",

    layout="wide"

)



st.title(

    "Employee Attrition Prediction System"

)



st.write(

    "Leave values as 0 to automatically use dataset mean values"

)
# =====================================================
# THEME TOGGLE
# =====================================================

theme = st.toggle("🌙 Dark Mode")

if theme:

    dark_theme = """
    <style>

    .stApp {
        background-color: #0E1117;
        color: white;
    }

    h1, h2, h3, h4, h5, h6, p, label, div, span {
        color: white !important;
    }

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        background-color: #262730 !important;
        color: white !important;
    }

    .stButton>button {
        background-color: #00EB93 !important;
        color: black !important;
        border-radius: 10px;
        border: none;
    }

    .stMetric {
        background-color: #262730;
        padding: 10px;
        border-radius: 10px;
    }

    div[data-baseweb="select"] > div {
        background-color: #262730 !important;
        color: white !important;
    }

    .stDataFrame {
        background-color: #262730 !important;
    }

    section[data-testid="stSidebar"] {
        background-color: #161A23;
    }

    </style>
    """

    st.markdown(dark_theme, unsafe_allow_html=True)

else:

    light_theme = """
    <style>

    .stApp {
        background-color: white;
        color: black;
    }

    h1, h2, h3, h4, h5, h6, p, label, div, span {
        color: black !important;
    }

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        background-color: white !important;
        color: black !important;
        border: 1px solid #ccc !important;
    }

    .stButton>button {
        background-color: #00EB93 !important;
        color: black !important;
        border-radius: 10px;
        border: none;
    }

    .stMetric {
        background-color: #F5F5F5;
        padding: 10px;
        border-radius: 10px;
    }

    section[data-testid="stSidebar"] {
        background-color: #F5F5F5;
    }

    </style>
    """

    st.markdown(light_theme, unsafe_allow_html=True)

# =====================================================

# PRESET CONFIGURATIONS

# =====================================================



PRESETS = {

    "high_risk": {

        "engagement_input": -0.8,

        "tenure_input": 12,

        "stress_input": 8.5,

        "promotion_input": 18,

        "external_ratio_input": 0.6,

        "internal_position_input": 2.0,

        "salary_stagnation_input": 20,

        "trend_input": -0.9,

        "sentiment_input": -0.8,

        "performance_input": 3.0,

        "conflict_input": 8.5

    },

    "low_risk": {

        "engagement_input": 0.9,

        "tenure_input": 60,

        "stress_input": 2.0,

        "promotion_input": 3,

        "external_ratio_input": 1.3,

        "internal_position_input": 8.0,

        "salary_stagnation_input": 2,

        "trend_input": 0.8,

        "sentiment_input": 0.9,

        "performance_input": 9.0,

        "conflict_input": 1.5

    }

}



# =====================================================

# SESSION STATE INITIALIZATION

# =====================================================



if "engagement_input" not in st.session_state:

    st.session_state.engagement_input = 0.0

if "tenure_input" not in st.session_state:

    st.session_state.tenure_input = 0

if "stress_input" not in st.session_state:

    st.session_state.stress_input = 0.0

if "promotion_input" not in st.session_state:

    st.session_state.promotion_input = 0

if "external_ratio_input" not in st.session_state:

    st.session_state.external_ratio_input = 0.0

if "internal_position_input" not in st.session_state:

    st.session_state.internal_position_input = 0.0

if "salary_stagnation_input" not in st.session_state:

    st.session_state.salary_stagnation_input = 0

if "trend_input" not in st.session_state:

    st.session_state.trend_input = 0.0

if "sentiment_input" not in st.session_state:

    st.session_state.sentiment_input = 0.0

if "performance_input" not in st.session_state:

    st.session_state.performance_input = 0.0

if "conflict_input" not in st.session_state:

    st.session_state.conflict_input = 0.0



# =====================================================

# PRESET BUTTONS

# =====================================================



st.markdown("### ⚡ Quick Presets")

preset_col1, preset_col2, preset_col3 = st.columns(3, gap="small")



with preset_col1:

    if st.button("⚠️ High Risk Employee", use_container_width=True):

        for key, value in PRESETS["high_risk"].items():

            st.session_state[key] = value

        st.success("High risk profile loaded!")

        st.rerun()



with preset_col2:

    if st.button("✅ Low Risk Employee", use_container_width=True):

        for key, value in PRESETS["low_risk"].items():

            st.session_state[key] = value

        st.success("Low risk profile loaded!")

        st.rerun()



with preset_col3:

    if st.button("🔄 Reset All", use_container_width=True):

        st.session_state.engagement_input = 0.0

        st.session_state.tenure_input = 0

        st.session_state.stress_input = 0.0

        st.session_state.promotion_input = 0

        st.session_state.external_ratio_input = 0.0

        st.session_state.internal_position_input = 0.0

        st.session_state.salary_stagnation_input = 0

        st.session_state.trend_input = 0.0

        st.session_state.sentiment_input = 0.0

        st.session_state.performance_input = 0.0

        st.session_state.conflict_input = 0.0

        st.info("All fields reset!")

        st.rerun()



st.divider()



# =====================================================

# INPUT SECTION

# =====================================================



col1, col2 = st.columns(2)



with col1:



    st.number_input(



        "Engagement Score",



        min_value=-1.0,

        max_value=1.0,



        value=st.session_state.engagement_input,



        step=0.1,

        key="engagement_input"

    )



    st.number_input(



        "Tenure Months",



        min_value=0,



        max_value=120,



        value=st.session_state.tenure_input,



        step=1,

        key="tenure_input"

    )



    st.number_input(



        "Stress Score",



        min_value=0.0,



        max_value=10.0,



        value=st.session_state.stress_input,



        step=0.1,

        key="stress_input"

    )



    st.number_input(



        "Promotion Delay",



        min_value=0,



        max_value=24,



        value=st.session_state.promotion_input,



        step=1,

        key="promotion_input"

    )



    st.number_input(



        "External Compensation Ratio",



        min_value=0.0,



        max_value=2.0,



        value=st.session_state.external_ratio_input,



        step=0.1,

        key="external_ratio_input"

    )



    st.number_input(



        "Internal Compensation Position",



        min_value=0.0,



        max_value=10.0,



        value=st.session_state.internal_position_input,



        step=1.0,

        key="internal_position_input"

    )



with col2:



    st.number_input(



        "Salary Stagnation",



        min_value=0,



        max_value=24,



        value=st.session_state.salary_stagnation_input,



        step=1,

        key="salary_stagnation_input"

    )



    st.number_input(



        "Engagement Trend",



        min_value=-1.0,



        max_value=1.0,



        value=st.session_state.trend_input,



        step=0.1,

        key="trend_input"

    )



    st.number_input(



        "Sentiment Score",



        min_value=-1.0,



        max_value=1.0,



        value=st.session_state.sentiment_input,



        step=0.1,

        key="sentiment_input"

    )



    st.number_input(



        "Performance Score",



        min_value=0.0,



        max_value=10.0,



        value=st.session_state.performance_input,



        step=0.1,

        key="performance_input"

    )



    st.number_input(



        "Conflict Score",



        min_value=0.0,



        max_value=10.0,



        value=st.session_state.conflict_input,



        step=0.1,

        key="conflict_input"

    )



# =====================================================

# PREDICT BUTTON

# =====================================================



if st.button(



    "Predict Attrition",

    use_container_width=True

):



    # =================================================

    # ORIGINAL VALUES

    # =================================================



    original_inputs = {



        "engagement"         : st.session_state.engagement_input,

        "tenure"             : st.session_state.tenure_input,

        "stress"             : st.session_state.stress_input,

        "promotion"          : st.session_state.promotion_input,

        "external_ratio"     : st.session_state.external_ratio_input,

        "internal_position"  : st.session_state.internal_position_input,

        "salary_stagnation"  : st.session_state.salary_stagnation_input,

        "trend"              : st.session_state.trend_input,

        "sentiment"          : st.session_state.sentiment_input,

        "performance"        : st.session_state.performance_input,

        "conflict"           : st.session_state.conflict_input

    }



    # =================================================

    # COUNT NON-ZERO VALUES

    # =================================================



    non_zero_count = sum(



        1



        for value in original_inputs.values()



        if value != 0

    )



    # =================================================

    # VALIDATION

    # =================================================



    if non_zero_count < 4:



        st.error(

            "❌ Insufficient values entered. Please enter at least 4 values."

        )



    else:



        # =============================================

        # REPLACE 0 WITH MEAN VALUES

        # =============================================



        processed_inputs = {}



        replaced_fields = []



        for key, value in original_inputs.items():



            if value == 0:



                processed_inputs[key] = (

                    MEAN_VALUES[key]

                )



                replaced_fields.append(

                    key

                )



            else:



                processed_inputs[key] = value



        # =============================================

        # BUILD INPUT ARRAY

        # =============================================



        employee_data = np.array([[



            processed_inputs["engagement"],

            processed_inputs["tenure"],

            processed_inputs["stress"],

            processed_inputs["promotion"],

            processed_inputs["external_ratio"],

            processed_inputs["internal_position"],

            processed_inputs["salary_stagnation"],

            processed_inputs["trend"],

            processed_inputs["sentiment"],

            processed_inputs["performance"],

            processed_inputs["conflict"]



        ]])



        employee_df = pd.DataFrame(



            employee_data,

            columns=FEATURE_NAMES

        )



        # =============================================

        # SHOW REPLACED VALUES WITH MEAN

        # =============================================



        if replaced_fields:

            st.info("📊 **Mean values applied for missing inputs:**")

            replacement_data = []

            for field in replaced_fields:

                replacement_data.append({

                    "Field": field.replace("_", " ").title(),

                    "Mean Value": MEAN_VALUES[field]

                })

            

            replacement_df = pd.DataFrame(replacement_data)

            st.dataframe(

                replacement_df,

                use_container_width=True,

                hide_index=True

            )



        # =============================================

        # MODEL PREDICTION

        # =============================================



        prediction = model.predict(

            employee_data

        )



        probability = model.predict_proba(

            employee_data

        )



        leave_probability = (

            probability[0][1] * 100

        )



        # =============================================

        # RESULT SECTION

        # =============================================



        st.divider()



        st.subheader(

            "Prediction Result"

        )



        if prediction[0] == 1:



            st.error(

                "⚠️ Employee is likely to LEAVE"

            )



        else:



            st.success(

                "✅ Employee is likely to STAY"

            )



        st.metric(



            "Leave Probability",



            f"{leave_probability:.2f}%"

        )



        st.progress(

            int(leave_probability)

        )



        # =============================================

        # SHAP EXPLANATION

        # =============================================



        try:



            explainer = shap.TreeExplainer(

                model

            )



            shap_values = explainer.shap_values(

                employee_df

            )



            # =========================================

            # HANDLE SHAP OUTPUTS

            # =========================================



            if isinstance(shap_values, list):



                shap_vals_leave = (

                    shap_values[1][0]

                )



                expected_value = (

                    explainer.expected_value[1]

                )



            else:



                shap_vals_leave = shap_values



                if len(shap_vals_leave.shape) == 3:



                    shap_vals_leave = (

                        shap_vals_leave[0, :, 1]

                    )



                elif len(shap_vals_leave.shape) == 2:



                    flat = shap_vals_leave.flatten()



                    if len(flat) == 22:



                        reshaped = flat.reshape(

                            11,

                            2

                        )



                        shap_vals_leave = (

                            reshaped[:, 1]

                        )



                    else:



                        shap_vals_leave = flat



                expected_value = (

                    explainer.expected_value

                )



                if isinstance(



                    expected_value,



                    (list, np.ndarray)

                ):



                    expected_value = (

                        expected_value[1]

                    )



            # =========================================

            # FINAL SHAP ARRAY

            # =========================================



            shap_vals_leave = np.array(

                shap_vals_leave

            ).flatten()



            # =========================================

            # SHAP EXPLANATION OBJECT

            # =========================================



            explanation = shap.Explanation(



                values=shap_vals_leave,



                base_values=float(

                    np.array(

                        expected_value

                    ).flatten()[0]

                ),



                data=employee_df.iloc[0].values,



                feature_names=FEATURE_NAMES

            )



            # =========================================

            # WATERFALL CHART

            # =========================================



            st.divider()



            st.subheader(

                "SHAP Waterfall Explanation"

            )



            fig1, ax1 = plt.subplots(

                figsize=(12, 6)

            )



            shap.plots.waterfall(



                explanation,



                max_display=11,



                show=False

            )



            st.pyplot(fig1)



            plt.close(fig1)



            # =========================================

            # FEATURE CONTRIBUTION TABLE

            # =========================================



            st.subheader(

                "Feature Contribution Table"

            )



            shap_df = pd.DataFrame({



                "Feature":

                FEATURE_NAMES,



                "Input Value":

                employee_df.iloc[0].values,



                "SHAP Contribution":

                shap_vals_leave

            })



            shap_df["Impact"] = np.where(



                shap_df["SHAP Contribution"] > 0,



                "Increases Attrition Risk",



                "Decreases Attrition Risk"

            )



            shap_df = shap_df.sort_values(



                by="SHAP Contribution",



                key=abs,



                ascending=False

            )



            st.dataframe(



                shap_df,



                use_container_width=True

            )

            # =============================================
            # EMPLOYEE SCORE CALCULATION
            # =============================================

            st.divider()

            st.subheader(
                "Employee Overall Score"
            )

            # =============================================
            # CALCULATE SCORES
            # =============================================

            risk_score = probability[0][1] * 100

            stability_score = 100 - risk_score

            # =============================================
            # DETERMINE STATUS
            # =============================================

            if stability_score >= 80:

                status = "Excellent Employee Stability"

            elif stability_score >= 60:

                status = "Moderate Stability"

            elif stability_score >= 40:

                status = "Risky Employee"

            else:

                status = "High Attrition Risk"

            # =============================================
            # DISPLAY METRICS
            # =============================================

            score_col1, score_col2 = st.columns(2)

            with score_col1:

                st.metric(
                    "Employee Stability Score",
                    f"{stability_score:.2f} / 100"
                )

            with score_col2:

                st.metric(
                    "Attrition Risk Score",
                    f"{risk_score:.2f} / 100"
                )

            # =============================================
            # PROGRESS BAR
            # =============================================

            st.progress(
                int(stability_score)
            )

            # =============================================
            # FINAL SUMMARY
            # =============================================

            st.info(
                f"""
                📊 Employee scored {stability_score:.2f} out of 100
                in overall stability assessment.

                Status: {status}
                """
            )

        except Exception as e:



            st.warning(

                f"SHAP Error: {e}"

            )

