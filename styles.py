def get_css():
    return """
    <style>
    * {
        box-sizing: border-box;
    }
    .main {
        background-color: #FFF8F0;
        padding: 1rem;
        max-width: 100vw;
        overflow-x: hidden;
    }
    .block-container {
        max-width: 100%;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    
    /* Sidebar styling - always white background */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] > div:first-child {
        background-color: #FFFFFF !important;
    }
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
    }
    
    /* Ensure sidebar text is readable on white background */
    [data-testid="stSidebar"] * {
        color: #262730 !important;
    }
    [data-testid="stSidebar"] .stRadio > label {
        color: #262730 !important;
    }
    [data-testid="stSidebar"] [data-baseweb="radio"] label {
        color: #262730 !important;
    }
    
    .course-card {
        background-color: #2D1B4E;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(45, 27, 78, 0.3);
        margin: 10px 0;
        border: 1px solid rgba(139, 92, 246, 0.2);
        color: #ffffff;
    }
    .course-card:hover {
        border-color: rgba(139, 92, 246, 0.5);
    }
    .stButton>button {
        background-color: #FF6B35;
        color: white;
        border: none;
        padding: 10px 20px;
        border-radius: 5px;
        font-weight: bold;
        width: 100%;
        min-height: 44px;
    }
    .stButton>button:hover {
        background-color: #E85A2C;
    }
    .college-detail-box {
        background-color: #1a1a2e;
        padding: 25px;
        border-radius: 12px;
        border-left: 5px solid #8B5CF6;
        box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        margin: 15px 0;
        color: #ffffff;
    }
    .comparison-card {
        background-color: #2D1B4E;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(45, 27, 78, 0.3);
        margin: 10px 0;
        border: 1px solid rgba(139, 92, 246, 0.2);
        color: #ffffff;
    }
    
    /* Tablet Responsive - 768px and below */
    @media screen and (max-width: 768px) {
        .main {
            padding: 0.5rem !important;
            max-width: 100vw !important;
        }
        .block-container {
            padding-left: 0.5rem !important;
            padding-right: 0.5rem !important;
            max-width: 100% !important;
        }
        h1 {
            font-size: 1.8rem !important;
        }
        h3 {
            font-size: 1.3rem !important;
        }
        .course-card {
            padding: 15px;
            margin: 8px 0;
            width: 100% !important;
            max-width: 100% !important;
        }
        .college-detail-box {
            padding: 18px;
            margin: 12px 0;
            width: 100% !important;
        }
        .comparison-card {
            padding: 15px;
            margin: 8px 0;
            width: 100% !important;
        }
        .stButton>button {
            padding: 12px 16px;
            font-size: 0.95rem;
        }
        [data-testid="column"] {
            min-width: 100% !important;
            flex: 1 1 100% !important;
            width: 100% !important;
        }
        .row-widget {
            width: 100% !important;
        }
        section[data-testid="stSidebar"] {
            width: 100% !important;
        }
    }
    
    /* Mobile Responsive - 480px and below */
    @media screen and (max-width: 480px) {
        .main {
            padding: 0.25rem !important;
            max-width: 100vw !important;
            overflow-x: hidden !important;
        }
        .block-container {
            padding-left: 0.5rem !important;
            padding-right: 0.5rem !important;
            max-width: 100vw !important;
        }
        h1 {
            font-size: 1.5rem !important;
            margin-bottom: 0.5rem !important;
        }
        h2 {
            font-size: 1.3rem !important;
        }
        h3 {
            font-size: 1.1rem !important;
        }
        .course-card {
            padding: 12px !important;
            margin: 6px 0 !important;
            border-radius: 8px !important;
            width: 100% !important;
            max-width: 100% !important;
            box-sizing: border-box !important;
        }
        .college-detail-box {
            padding: 15px !important;
            margin: 10px 0 !important;
            border-radius: 10px !important;
            border-left-width: 3px !important;
            width: 100% !important;
            max-width: 100% !important;
            box-sizing: border-box !important;
        }
        .comparison-card {
            padding: 12px !important;
            margin: 6px 0 !important;
            border-radius: 8px !important;
            width: 100% !important;
            max-width: 100% !important;
            box-sizing: border-box !important;
        }
        .stButton>button {
            padding: 14px 12px;
            font-size: 0.9rem;
            min-height: 48px;
            width: 100% !important;
        }
        [data-testid="stSidebar"] {
            min-width: 100% !important;
        }
        [data-testid="column"] {
            min-width: 100% !important;
            flex: 1 1 100% !important;
            width: 100% !important;
            max-width: 100% !important;
        }
        .stRadio > div {
            flex-direction: column;
        }
        div[data-baseweb="select"] {
            font-size: 0.9rem;
            width: 100% !important;
        }
        .stSlider {
            padding: 0.5rem 0;
            width: 100% !important;
        }
        .stDataFrame {
            width: 100% !important;
            overflow-x: auto !important;
        }
        .row-widget {
            width: 100% !important;
        }
        .element-container {
            width: 100% !important;
        }
    }
    
    /* Touch-friendly interactions */
    @media (hover: none) and (pointer: coarse) {
        .stButton>button {
            min-height: 48px;
            padding: 14px 20px;
        }
        .course-card {
            margin: 10px 0;
        }
    }
    
    /* Ensure text remains readable on all screens */
    @media screen and (max-width: 768px) {
        p, div, span {
            font-size: 0.95rem;
        }
    }
    
    @media screen and (max-width: 480px) {
        p, div, span {
            font-size: 0.9rem;
        }
    }
    </style>
"""
