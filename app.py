"""Streamlit web dashboard for AutoTest-Pro X"""

import streamlit as st
from core.engine import run_full_test
from utils.report_generator import generate_report
from utils.logger import logger
from config import STREAMLIT_PAGE_TITLE, STREAMLIT_PAGE_ICON, STREAMLIT_LAYOUT


# ===== PAGE CONFIG =====
st.set_page_config(
    page_title=STREAMLIT_PAGE_TITLE,
    page_icon=STREAMLIT_PAGE_ICON,
    layout=STREAMLIT_LAYOUT,
    initial_sidebar_state="expanded"
)

# ===== CUSTOM CSS =====
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        font-size: 3em;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .metric-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .success-box {
        background-color: #d4edda;
        color: #155724;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .warning-box {
        background-color: #fff3cd;
        color: #856404;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .danger-box {
        background-color: #f8d7da;
        color: #721c24;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# ===== SIDEBAR =====
st.sidebar.markdown("### 📊 AutoTest-Pro X")
st.sidebar.markdown("---")
page = st.sidebar.radio("Navigation", ["🏠 Home", "🔧 Test", "📋 About"])

# ===== HOME PAGE =====
if page == "🏠 Home":
    st.markdown('<div class="main-header">🚀 AutoTest-Pro X</div>', unsafe_allow_html=True)
    st.markdown("#### Advanced Website Testing & Analysis Tool")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="metric-box">
        <h3>🔗 Link Checker</h3>
        <p>Validate all links on your website</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-box">
        <h3>⏱️ Performance</h3>
        <p>Measure website load times</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-box">
        <h3>🔐 Security</h3>
        <p>Scan for security vulnerabilities</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.info("👉 Go to **Test** page to analyze your website!")

# ===== TEST PAGE =====
elif page == "🔧 Test":
    st.title("🔧 Website Analysis")
    
    url = st.text_input(
        "🌐 Enter Website URL",
        placeholder="https://example.com",
        help="Enter the URL you want to test"
    )
    
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        run_button = st.button("▶️ Run Test", use_container_width=True)
    with col2:
        clear_button = st.button("🔄 Clear", use_container_width=True)
    
    if clear_button:
        st.session_state.clear()
        st.rerun()
    
    if run_button:
        if not url:
            st.error("❌ Please enter a URL")
        else:
            try:
                with st.spinner("⏳ Running tests... Please wait..."):
                    logger.info(f"Streamlit: Testing {url}")
                    data = run_full_test(url)
                    report_path = generate_report(data)
                
                # ===== DISPLAY RESULTS =====
                st.success("✅ Tests completed successfully!")
                
                # Summary metrics
                st.markdown("### 📊 Summary")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Load Time", f"{data['load_time']}s", "⏱️")
                with col2:
                    st.metric("Total Links", data['total_links'], "🔗")
                with col3:
                    st.metric("Working", data['working_links_count'], "✅")
                with col4:
                    st.metric("Broken", data['broken_links_count'], "❌")
                
                # Detailed sections
                st.markdown("---")
                
                # Performance
                st.markdown("### ⏱️ Performance Analysis")
                perf_color = "green" if data['load_time'] < 2 else "orange" if data['load_time'] < 5 else "red"
                st.markdown(f"<div class='metric-box'><h4>Load Time: {data['load_time']}s</h4></div>", unsafe_allow_html=True)
                if data['load_time'] < 2:
                    st.success("🟢 Excellent performance!")
                elif data['load_time'] < 5:
                    st.warning("🟡 Good performance")
                else:
                    st.error("🔴 Slow loading - consider optimization")
                
                # Links section
                st.markdown("### 🔗 Links Analysis")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("#### ✅ Working Links")
                    if data['working_links']:
                        with st.expander(f"View {len(data['working_links'])} working links"):
                            for link in data['working_links'][:20]:
                                st.caption(link)
                            if len(data['working_links']) > 20:
                                st.caption(f"... and {len(data['working_links']) - 20} more")
                    else:
                        st.info("No working links found")
                
                with col2:
                    st.markdown("#### ❌ Broken Links")
                    if data['broken_links']:
                        with st.expander(f"View {len(data['broken_links'])} broken links"):
                            for link in data['broken_links'][:20]:
                                st.error(link)
                            if len(data['broken_links']) > 20:
                                st.error(f"... and {len(data['broken_links']) - 20} more")
                    else:
                        st.success("No broken links! ✅")
                
                # Security section
                st.markdown("### 🔐 Security Scan")
                if data['security_issues']:
                    for issue in data['security_issues']:
                        st.warning(f"⚠️ {issue}")
                else:
                    st.success("✅ No major security issues found!")
                
                # Download report
                st.markdown("---")
                with open(report_path, "rb") as f:
                    st.download_button(
                        label="📥 Download PDF Report",
                        data=f.read(),
                        file_name=f"{data['url'].split('//')[1].split('/')[0]}_report.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
            
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                logger.error(f"Streamlit error: {e}")

# ===== ABOUT PAGE =====
elif page == "📋 About":
    st.title("📋 About AutoTest-Pro X")
    
    st.markdown("""
    ## What is AutoTest-Pro X?
    
    AutoTest-Pro X is a comprehensive website testing and analysis platform that helps you:
    
    ### 🔗 **Link Validation**
    - Automatically crawl and check all links on your website
    - Identify broken links that need fixing
    - Verify link health and accessibility
    
    ### ⏱️ **Performance Analysis**
    - Measure website load times
    - Get performance ratings
    - Identify optimization opportunities
    
    ### 🔐 **Security Scanning**
    - Check for missing security headers
    - Validate HTTPS implementation
    - Identify common security vulnerabilities
    
    ### 📄 **Automated Reports**
    - Generate detailed PDF reports
    - Share findings with stakeholders
    - Track improvements over time
    
    ---
    
    ## Features
    
    ✅ **Fast & Reliable** - Optimized for quick scanning  
    ✅ **Comprehensive** - Multiple testing modules  
    ✅ **User-Friendly** - Both CLI and Web UI  
    ✅ **Professional Reports** - PDF exports  
    ✅ **Error Handling** - Robust error recovery  
    
    ---
    
    ## Technologies
    
    - **Python 3.10+**
    - **Streamlit** - Web interface
    - **Requests** - HTTP client
    - **BeautifulSoup** - HTML parsing
    - **ReportLab** - PDF generation
    
    ---
    
    ## Contact & Support
    
    📧 Email: support@autotestpro.com  
    🐙 GitHub: github.com/Aftab-73/AutoTest-Pro-X  
    💬 Issues: GitHub Issues
    """)

st.markdown("---")
st.caption("🚀 AutoTest-Pro X v1.0.0 | Developed with ❤️")