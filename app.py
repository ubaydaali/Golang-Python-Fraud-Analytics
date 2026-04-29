import streamlit as st
import subprocess
import json
import time
import graphviz

st.set_page_config(page_title="ARGUS Intelligence", page_icon="👁️", layout="wide")

# CSS لتخصيص الواجهة لتشبه أنظمة Palantir العسكرية/الاستخباراتية
st.markdown("""
    <style>
    .reportview-container .main .block-container{max-width: 95%;}
    div.stButton > button:first-child {
        background-color: #000000;
        color: #d4af37;
        border: 1px solid #d4af37;
        width: 100%;
        border-radius: 4px;
        transition: 0.3s;
    }
    div.stButton > button:first-child:hover {
        background-color: #d4af37;
        color: #000000;
        box-shadow: 0 0 15px rgba(212, 175, 55, 0.5);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("👁️ ARGUS: Distributed Fraud Graph Analytics")
st.markdown("##### *Polyglot Architecture: Python C2 Gateway orchestrating a hyper-concurrent Golang Graph Engine.*")
st.divider()

# تقسيم الشاشة إلى أعمدة والتحكم الجانبي
with st.sidebar:
    st.header("⚙️ Engine Parameters")
    nodes_count = st.slider("Target Nodes (Accounts)", min_value=10000, max_value=500000, value=100000, step=10000)
    ring_depth = st.slider("Fraud Ring Depth (Hops)", min_value=3, max_value=10, value=5)
    st.markdown("---")
    st.info("💡 **Polyglot Design:** These parameters are passed via IPC to the compiled Golang binary, which processes the graph in memory and returns JSON.")

# تبويبات (Tabs) لتنظيم الواجهة كالمحترفين
tab_dashboard, tab_topology, tab_logs = st.tabs(["📊 Intelligence Dashboard", "🕸️ Graph Topology", "📝 Raw Execution Logs"])

if st.sidebar.button("🚀 Execute Distributed Graph Analysis"):
    
    with tab_dashboard:
        status_text = st.empty()
        progress_bar = st.progress(0)
        
        status_text.write("Compiling Golang Intelligence Core...")
        try:
            subprocess.run(["go", "build", "-o", "go_engine/argus", "src/argus_core.go"], check=True)
        except FileNotFoundError:
            st.error("⚠️ Local Golang Compiler Missing. Deploy to Streamlit Cloud.")
            st.stop()
            
        for i in range(100):
            time.sleep(0.01)
            progress_bar.progress(i + 1)
            
        status_text.write("Executing Goroutines and parsing network adjacency list...")
        
        # استدعاء محرك Go وتمرير المتغيرات والتقاط النتيجة (JSON IPC)
        start_py = time.time()
        result = subprocess.run(["./go_engine/argus", str(nodes_count), str(ring_depth)], capture_output=True, text=True)
        end_py = time.time()
        
        try:
            data = json.loads(result.stdout)
            
            # عرض المقاييس (Metrics) بشكل فخم
            st.subheader("⚡ Core Execution Metrics")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Nodes Processed", f"{data['total_nodes']:,}")
            col2.metric("Total Edges (Relations)", f"{data['total_edges']:,}")
            col3.metric("Go Execution Time", f"{data['execution_time_ms']} ms", delta="-Ultra Fast", delta_color="inverse")
            col4.metric("Fraud Rings Detected", len(data['fraud_rings']))
            
            st.success("✅ Analysis Complete. Graph topology extracted.")
            
            # التبويب الثاني: رسم المخطط باستخدام Graphviz
            with tab_topology:
                st.subheader("🕸️ Visualizing Detected Anomaly Rings")
                graph = graphviz.Digraph(engine='neato')
                graph.attr(bgcolor='#0e1117', color='white', fontcolor='white')
                graph.attr('node', color='#d4af37', fontcolor='#d4af37', style='filled', fillcolor='#1a1a1a', shape='circle')
                graph.attr('edge', color='#ff4b4b', penwidth='2.0')
                
                for idx, ring in enumerate(data['fraud_rings']):
                    # ربط العقد بشكل دائري لتوضيح غسيل الأموال
                    for i in range(len(ring)):
                        source = f"ACC_{ring[i]}"
                        target = f"ACC_{ring[(i+1) % len(ring)]}" # العودة للعقدة الأولى لإغلاق الدائرة
                        graph.edge(source, target, label=f" Tx_{idx}")
                
                st.graphviz_chart(graph)
                st.caption("Red edges indicate circular money flow (Layering/Integration phase of money laundering).")

            # التبويب الثالث: السجلات الخام
            with tab_logs:
                st.subheader("📝 Golang Raw JSON Output (IPC Payload)")
                st.json(data)
                
        except json.JSONDecodeError:
            st.error("Failed to decode Golang output. Check compilation.")
            st.code(result.stdout)

st.sidebar.markdown("<br><br><br><br><center><span style='color:#888; font-size:12px;'>Executive Architect: UBAYDA ALİ</span></center>", unsafe_allow_html=True)
