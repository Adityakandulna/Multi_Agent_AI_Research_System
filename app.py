import streamlit as st
import asyncio
from pipeline import run_research_pipeline
import time

st.set_page_config(
    page_title="AI Research Lab - Multi-Agent System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Custom CSS for modern UI
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

/* Main container */
.main-header {
    text-align: center;
    padding: 2rem 0 1rem 0;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 0 0 20px 20px;
    margin-bottom: 2rem;
}

.main-header h1 {
    font-size: 2.5rem;
    font-weight: 800;
    color: white;
    margin: 0;
    letter-spacing: -1px;
}

.main-header p {
    color: rgba(255,255,255,0.9);
    font-size: 1rem;
    margin-top: 0.5rem;
}

/* Input section */
.input-container {
    background: white;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    margin-bottom: 2rem;
}

/* Status card */
.status-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 1rem;
    border-radius: 10px;
    color: white;
    margin-bottom: 1rem;
    text-align: center;
}

/* Step indicators */
.step-container {
    display: flex;
    justify-content: space-between;
    margin: 2rem 0;
    position: relative;
}

.step {
    flex: 1;
    text-align: center;
    position: relative;
    z-index: 2;
}

.step-number {
    width: 40px;
    height: 40px;
    background: #e0e0e0;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 0.5rem auto;
    font-weight: bold;
    color: #666;
    transition: all 0.3s;
}

.step.active .step-number {
    background: #667eea;
    color: white;
    transform: scale(1.1);
}

.step.completed .step-number {
    background: #4caf50;
    color: white;
}

.step-label {
    font-size: 0.85rem;
    font-weight: 500;
    color: #666;
}

.step.active .step-label {
    color: #667eea;
    font-weight: 600;
}

.step.completed .step-label {
    color: #4caf50;
}

/* Result containers */
.result-container {
    background: #f8f9fa;
    border-radius: 10px;
    padding: 1.5rem;
    margin-top: 1rem;
    border-left: 4px solid #667eea;
}

.result-title {
    font-size: 1.2rem;
    font-weight: 700;
    margin-bottom: 1rem;
    color: #333;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.result-content {
    background: white;
    padding: 1rem;
    border-radius: 8px;
    max-height: 400px;
    overflow-y: auto;
    font-size: 0.9rem;
    line-height: 1.6;
    color: #555;
}

/* Metrics */
.metric-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
    margin-top: 1rem;
}

.metric-card {
    background: white;
    padding: 1rem;
    border-radius: 10px;
    text-align: center;
    box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}

.metric-value {
    font-size: 1.5rem;
    font-weight: 700;
    color: #667eea;
}

.metric-label {
    font-size: 0.8rem;
    color: #666;
    margin-top: 0.25rem;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: #f1f1f1;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb {
    background: #888;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #555;
}

/* Expander */
.streamlit-expanderHeader {
    font-weight: 600;
    background-color: #f8f9fa;
}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'pipeline_state' not in st.session_state:
    st.session_state.pipeline_state = None
if 'is_running' not in st.session_state:
    st.session_state.is_running = False
if 'current_step' not in st.session_state:
    st.session_state.current_step = 0
if 'steps_completed' not in st.session_state:
    st.session_state.steps_completed = []

# Header
st.markdown("""
<div class="main-header">
    <h1>🤖 AI Research Lab</h1>
    <p>Multi-Agent Research System | Search → Scrape → Write → Critique</p>
</div>
""", unsafe_allow_html=True)

# Main input section
with st.container():
    col1, col2 = st.columns([3, 1])
    with col1:
        topic = st.text_input(
            "Research Topic",
            placeholder="e.g., Latest breakthroughs in quantum computing 2025",
            label_visibility="collapsed",
            disabled=st.session_state.is_running
        )
    with col2:
        run_button = st.button(
            "🚀 Start Research",
            type="primary",
            disabled=st.session_state.is_running or not topic,
            use_container_width=True
        )

# Suggestions
if not topic:
    st.markdown("**Popular topics:**")
    cols = st.columns(5)
    suggestions = [
        "LLM agents 2025",
        "CRISPR gene editing",
        "Fusion energy progress",
        "Quantum computing 2025",
        "Mars colonization plans"
    ]
    for i, suggestion in enumerate(suggestions):
        with cols[i]:
            if st.button(suggestion, use_container_width=True):
                st.session_state.topic_input = suggestion
                st.rerun()

# Step indicators
if st.session_state.is_running or st.session_state.pipeline_state:
    st.markdown("### 📋 Research Pipeline")
    
    steps = [
        "🔍 Search Agent",
        "📖 Reader Agent", 
        "✍️ Writer Chain",
        "🎯 Critic Chain"
    ]
    
    cols = st.columns(4)
    for i, (col, step) in enumerate(zip(cols, steps)):
        with col:
            if i in st.session_state.steps_completed:
                st.markdown(f"""
                <div class="step completed">
                    <div class="step-number">✓</div>
                    <div class="step-label">{step}</div>
                </div>
                """, unsafe_allow_html=True)
            elif i == st.session_state.current_step and st.session_state.is_running:
                st.markdown(f"""
                <div class="step active">
                    <div class="step-number">{i+1}</div>
                    <div class="step-label">{step}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="step">
                    <div class="step-number">{i+1}</div>
                    <div class="step-label">{step}</div>
                </div>
                """, unsafe_allow_html=True)

# Run pipeline
if run_button and topic:
    st.session_state.is_running = True
    st.session_state.current_step = 0
    st.session_state.steps_completed = []
    st.session_state.pipeline_state = None
    
    # Status placeholder
    status_placeholder = st.empty()
    
    try:
        # Step 1: Search
        with status_placeholder.container():
            st.info("🔍 **Step 1:** Searching the web for relevant information...")
        
        # Create a placeholder for streaming updates
        search_placeholder = st.empty()
        
        # Run the pipeline (this will execute all steps)
        # Note: Since run_research_pipeline is synchronous, we'll show loading states
        with st.spinner("Processing..."):
            result = run_research_pipeline(topic)
        
        # Update UI with results
        st.session_state.pipeline_state = result
        st.session_state.steps_completed = [0, 1, 2, 3]
        st.session_state.current_step = -1
        
        # Display results in organized sections
        st.markdown("---")
        st.markdown("## 📊 Research Results")
        
        # Create tabs for different sections
        tab1, tab2, tab3, tab4 = st.tabs(["📝 Final Report", "🔬 Critic Review", "🔍 Search Results", "📄 Scraped Content"])
        
        with tab1:
            st.markdown(result.get('report', 'No report generated'))
            
            # Download button
            if result.get('report'):
                st.download_button(
                    label="📥 Download Report",
                    data=result['report'],
                    file_name=f"research_report_{topic[:50].replace(' ', '_')}.md",
                    mime="text/markdown",
                    use_container_width=True
                )
        
        with tab2:
            feedback = result.get('feedback', 'No feedback available')
            st.markdown(feedback)
            
            # Try to extract score if present
            if "Score:" in feedback:
                try:
                    score_line = [line for line in feedback.split('\n') if 'Score:' in line][0]
                    score = score_line.split('Score:')[1].strip()
                    st.markdown(f"""
                    <div class="metric-container">
                        <div class="metric-card">
                            <div class="metric-value">{score}</div>
                            <div class="metric-label">Quality Score</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                except:
                    pass
        
        with tab3:
            with st.expander("View Search Results", expanded=True):
                st.markdown(result.get('search_results', 'No search results available'))
        
        with tab4:
            with st.expander("View Scraped Content", expanded=True):
                st.markdown(result.get('scraped_content', 'No scraped content available'))
        
        # Show metrics
        st.markdown("---")
        st.markdown("## 📈 Pipeline Metrics")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Search Results Length", f"{len(result.get('search_results', '')):,} chars")
        with col2:
            st.metric("Scraped Content Length", f"{len(result.get('scraped_content', '')):,} chars")
        with col3:
            st.metric("Report Length", f"{len(result.get('report', '')):,} chars")
        
        # Success message
        st.success("✅ Research pipeline completed successfully!")
        
    except Exception as e:
        st.error(f"❌ Error occurred: {str(e)}")
        st.exception(e)
    
    finally:
        st.session_state.is_running = False
        status_placeholder.empty()

# Display previous results if available
elif st.session_state.pipeline_state and not st.session_state.is_running:
    result = st.session_state.pipeline_state
    
    st.markdown("---")
    st.markdown("## 📊 Previous Research Results")
    
    tab1, tab2 = st.tabs(["📝 Report", "🔬 Review"])
    
    with tab1:
        st.markdown(result.get('report', 'No report available')[:5000])
        if result.get('report') and len(result.get('report')) > 5000:
            st.info("Report truncated. Download for full content.")
        
        if result.get('report'):
            st.download_button(
                label="📥 Download Report",
                data=result['report'],
                file_name="research_report.md",
                mime="text/markdown"
            )
    
    with tab2:
        st.markdown(result.get('feedback', 'No feedback available'))

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.8rem;">
    Built with Streamlit | Powered by LangChain Agents | AI Research System
</div>
""", unsafe_allow_html=True)