import { useEffect, useMemo, useState } from "react";
import {
  Activity, AlertCircle, ArrowUpRight, Calculator, CheckCircle2,
  CreditCard, Database, History, LayoutDashboard, Lightbulb,
  Menu, Search, ShieldCheck, Users, Wallet, X, TrendingUp
} from "lucide-react";
import {
  ResponsiveContainer, LineChart, Line, XAxis, YAxis, CartesianGrid,
  Tooltip, BarChart, Bar
} from "recharts";
import api from "./services/api";

const nav = [
  ["Dashboard", LayoutDashboard],
  ["Credit Analysis", Activity],
  ["Recommendations", Lightbulb],
  ["Simulator", Calculator],
  ["History", History],
  ["Demo Customers", Users],
];

const money = (n) => `₹${Number(n || 0).toLocaleString("en-IN")}`;
const dateLabel = (v) => v ? new Date(v).toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" }) : "—";

function App() {
  const [page, setPage] = useState("Dashboard");
  const [menuOpen, setMenuOpen] = useState(false);
  const [stats, setStats] = useState(null);
  const [history, setHistory] = useState([]);
  const [customers, setCustomers] = useState([]);
  const [selectedCustomer, setSelectedCustomer] = useState(null);
  const [customerHistory, setCustomerHistory] = useState([]);
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState("");
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");
  const [form, setForm] = useState({
    credit_score: 650, credit_limit: 100000, outstanding_balance: 45000,
    missed_payments: 2, credit_age: 2, credit_enquiries: 3,
  });
  const [sim, setSim] = useState({ credit_limit: 100000, outstanding_balance: 20000 });
  const [simResult, setSimResult] = useState(null);

  const refresh = async () => {
    try {
      const [s, h, c] = await Promise.all([
        api.get("/dashboard/stats"), api.get("/history"), api.get("/customers"),
      ]);
      setStats(s.data);
      setHistory(h.data);
      setCustomers(c.data);
    } catch {
      setError("Could not connect to the backend. Start FastAPI on port 8000 and refresh.");
    }
  };

  useEffect(() => { refresh(); }, []);

  useEffect(() => {
    const load = async () => {
      try {
        const response = await api.get("/customers", {
          params: { search, health_status: filter },
        });
        setCustomers(response.data);
      } catch { /* Main refresh displays connection errors. */ }
    };
    const timer = setTimeout(load, 200);
    return () => clearTimeout(timer);
  }, [search, filter]);

  const setField = (e) => setForm((old) => ({ ...old, [e.target.name]: Number(e.target.value) }));

  const submitAnalysis = async (e) => {
    e.preventDefault();
    setError(""); setNotice(""); setLoading(true);
    try {
      const response = await api.post("/analyze", form);
      setAnalysis(response.data);
      setNotice("Your credit health analysis has been saved.");
      await refresh();
      setPage("Recommendations");
    } catch (err) {
      setError(err.response?.data?.detail || "Analysis failed. Please check your inputs.");
    } finally { setLoading(false); }
  };

  const submitSimulation = async (e) => {
    e.preventDefault(); setError(""); setSimResult(null);
    try {
      const response = await api.post("/simulate", sim);
      setSimResult(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || "Simulation failed.");
    }
  };

  const openCustomer = async (id) => {
    try {
      const [detail, timeline] = await Promise.all([
        api.get(`/customers/${id}`), api.get(`/customers/${id}/history`),
      ]);
      setSelectedCustomer(detail.data);
      setCustomerHistory(timeline.data);
    } catch { setError("Could not load customer details."); }
  };

  const loadDemo = async (reset = false) => {
    setError(""); setNotice("");
    try {
      const response = await api.post(reset ? "/demo/reset" : "/demo/seed");
      setNotice(response.data.message);
      await refresh();
    } catch { setError("Unable to load demo data."); }
  };

  const deleteHistory = async (id) => {
    if (!window.confirm("Delete this analysis record?")) return;
    try { await api.delete(`/history/${id}`); await refresh(); setNotice("Analysis deleted."); }
    catch { setError("Could not delete this analysis."); }
  };

  const currentUtil = analysis?.analysis?.utilization ?? (form.outstanding_balance / form.credit_limit * 100);
  const recommendations = analysis?.recommendations || [];
  const latestHistory = history.slice(0, 8);

  const renderDashboard = () => (
    <>
      <PageTitle title="Overview" subtitle="A clear picture of credit health across your demo portfolio."
        action={<button className="btn primary" onClick={() => setPage("Credit Analysis")}>New analysis <ArrowUpRight size={16}/></button>} />
      <div className="notice demo"><ShieldCheck size={17}/> DEMO MODE — All preloaded customer data is fictional.</div>
      <div className="stats-grid">
        <Stat icon={Users} label="Demo customers" value={stats?.customer_count ?? "—"} hint="Fictional profiles"/>
        <Stat icon={TrendingUp} label="Average credit score" value={stats?.average_score ?? "—"} hint="Latest snapshot per profile"/>
        <Stat icon={CreditCard} label="Average utilization" value={`${stats?.average_utilization ?? "—"}%`} hint="Across latest snapshots"/>
        <Stat icon={AlertCircle} label="Need attention" value={stats?.needs_attention ?? "—"} hint="Rule-based health flags"/>
      </div>
      <div className="grid-two">
        <section className="panel">
          <PanelTitle title="Credit score trend" subtitle="Average demo portfolio score over sample snapshots"/>
          {stats?.score_trend?.length ? <div className="chart"><ResponsiveContainer width="100%" height="100%">
            <LineChart data={stats.score_trend}><CartesianGrid strokeDasharray="3 3" vertical={false}/><XAxis dataKey="date"/><YAxis domain={[300,900]}/><Tooltip/><Line type="monotone" dataKey="average_score" stroke="#21835e" strokeWidth={3} dot={{r:4}}/></LineChart>
          </ResponsiveContainer></div> : <Empty text="No trend data available."/>}
        </section>
        <section className="panel">
          <PanelTitle title="Credit score distribution" subtitle="Latest snapshot by score range"/>
          {stats?.score_distribution?.length ? <div className="chart"><ResponsiveContainer width="100%" height="100%">
            <BarChart data={stats.score_distribution}><CartesianGrid strokeDasharray="3 3" vertical={false}/><XAxis dataKey="name"/><YAxis allowDecimals={false}/><Tooltip/><Bar dataKey="value" fill="#2d8b68" radius={[6,6,0,0]}/></BarChart>
          </ResponsiveContainer></div> : <Empty text="No distribution data available."/>}
        </section>
      </div>
      <section className="panel">
        <PanelTitle title="Recent demo activity" subtitle="Latest sample customer assessments"/>
        <div className="table-wrap"><table><thead><tr><th>Customer</th><th>Score</th><th>Health status</th><th>Date</th></tr></thead>
          <tbody>{(stats?.recent_activity || []).map((r) => <tr key={r.id}><td>{r.customer_name}</td><td>{r.credit_score}</td><td><Status value={r.health_status}/></td><td>{dateLabel(r.created_at)}</td></tr>)}</tbody>
        </table></div>
      </section>
      <div className="inline-actions"><button className="btn secondary" onClick={() => loadDemo(false)}><Database size={16}/> Load demo data</button><button className="btn ghost" onClick={() => loadDemo(true)}>Reset demo data</button></div>
    </>
  );

  const renderAnalysis = () => (
    <>
      <PageTitle title="Credit analysis" subtitle="Enter sample or manually supplied details to assess credit health."/>
      <form className="panel form-panel" onSubmit={submitAnalysis}>
        <div className="form-grid">
          {[
            ["credit_score","Current credit score (300–900)",300,900,1],
            ["credit_limit","Total credit limit (₹)",1,100000000,1],
            ["outstanding_balance","Outstanding balance (₹)",0,100000000,1],
            ["missed_payments","Missed payments in last 12 months",0,100,1],
            ["credit_age","Credit history age (years)",0,100,0.5],
            ["credit_enquiries","Recent credit enquiries",0,100,1],
          ].map(([name,label,min,max,step]) => <div className="field" key={name}>
            <label>{label}</label><input type="number" name={name} min={min} max={max} step={step} value={form[name]} onChange={setField} required/>
          </div>)}
        </div>
        <div className="notice info"><AlertCircle size={17}/> Use fictional or manually entered information. Never enter bank passwords, OTPs or sensitive credentials.</div>
        <button className="btn primary" disabled={loading}>{loading ? "Analysing…" : "Analyse my credit"}</button>
      </form>
      {analysis && <section className="panel result-panel"><h3>Latest result</h3><div className="stats-grid compact">
        <Stat label="Score entered" value={analysis.credit_score}/><Stat label="Utilization" value={`${analysis.analysis.utilization}%`}/><Stat label="Health status" value={analysis.analysis.health_status}/>
      </div></section>}
    </>
  );

  const renderRecommendations = () => (
    <>
      <PageTitle title="Recommendations" subtitle="Practical actions generated from the latest analysis."/>
      {!analysis ? <Empty text="Run a credit analysis first to generate personalized recommendations."/> :
        <div className="recommendation-list">{recommendations.map((r,i) => <div className="panel recommendation" key={i}>
          <div className="rec-icon"><Lightbulb/></div><div><div className="row-between"><h3>{r.title}</h3><Priority value={r.priority}/></div>
            <p>{r.description}</p><small>{r.category} · {r.reason}</small></div>
        </div>)}</div>}
    </>
  );

  const renderSimulator = () => (
    <>
      <PageTitle title="Credit simulator" subtitle="Explore hypothetical changes to credit utilization."/>
      <form className="panel form-panel" onSubmit={submitSimulation}>
        <div className="form-grid">
          <div className="field"><label>Credit limit (₹)</label><input type="number" min="1" value={sim.credit_limit} onChange={e=>setSim({...sim,credit_limit:Number(e.target.value)})}/></div>
          <div className="field"><label>Hypothetical balance (₹)</label><input type="number" min="0" value={sim.outstanding_balance} onChange={e=>setSim({...sim,outstanding_balance:Number(e.target.value)})}/></div>
        </div><button className="btn primary">Simulate utilization</button>
      </form>
      {simResult && <section className="panel simulation"><span className="eyebrow">HYPOTHETICAL UTILIZATION</span><h2>{simResult.utilization}%</h2><Status value={simResult.status}/><p>{simResult.message}</p></section>}
    </>
  );

  const renderHistory = () => (
    <>
      <PageTitle title="Analysis history" subtitle="Your manually submitted analyses, saved in SQLite."/>
      <section className="panel"><div className="table-wrap"><table><thead><tr><th>Date</th><th>Score</th><th>Utilization</th><th>Status</th><th></th></tr></thead>
        <tbody>{history.map(r=><tr key={r.id}><td>{dateLabel(r.created_at)}</td><td>{r.credit_score}</td><td>{r.utilization}%</td><td><Status value={r.health_status}/></td><td><button className="text-btn danger" onClick={()=>deleteHistory(r.id)}>Delete</button></td></tr>)}</tbody></table>
        {!history.length && <Empty text="No user analyses yet. Demo customer history is shown in Demo Customers."/>}
      </div></section>
    </>
  );

  const renderCustomers = () => (
    <>
      <PageTitle title="Demo customers" subtitle="Explore fictional customer profiles and their sample credit histories."/>
      <div className="notice demo"><ShieldCheck size={17}/> DEMO DATA — These names and financial profiles are entirely fictional.</div>
      <div className="toolbar"><div className="search"><Search size={17}/><input placeholder="Search customers…" value={search} onChange={e=>setSearch(e.target.value)}/></div>
        <select value={filter} onChange={e=>setFilter(e.target.value)}><option value="">All health statuses</option><option>Healthy</option><option>Needs Attention</option><option>High Risk</option></select></div>
      <section className="panel table-wrap"><table><thead><tr><th>Customer</th><th>Score</th><th>Utilization</th><th>Health</th><th>Latest analysis</th><th></th></tr></thead>
        <tbody>{customers.map(c=><tr key={c.id}><td><strong>{c.name}</strong><small className="subcell">Fictional demo profile</small></td><td>{c.credit_score}</td><td>{c.utilization}%</td><td><Status value={c.health_status}/></td><td>{dateLabel(c.created_at)}</td><td><button className="text-btn" onClick={()=>openCustomer(c.id)}>View details</button></td></tr>)}</tbody>
      </table>{!customers.length && <Empty text="No matching demo customers found."/>}</section>
      {selectedCustomer && <section className="panel detail-panel">
        <div className="row-between"><div><span className="eyebrow">FICTIONAL CUSTOMER PROFILE</span><h2>{selectedCustomer.customer.name}</h2></div><button className="icon-btn" onClick={()=>setSelectedCustomer(null)}><X/></button></div>
        <div className="stats-grid compact"><Stat label="Credit score" value={selectedCustomer.analysis.credit_score}/><Stat label="Utilization" value={`${selectedCustomer.analysis.utilization}%`}/><Stat label="Outstanding balance" value={money(selectedCustomer.analysis.outstanding_balance)}/><Stat label="Credit limit" value={money(selectedCustomer.analysis.credit_limit)}/></div>
        <h3>Historical score snapshots</h3><div className="chart"><ResponsiveContainer width="100%" height="100%"><LineChart data={customerHistory}><CartesianGrid strokeDasharray="3 3"/><XAxis dataKey="created_at" tickFormatter={dateLabel}/><YAxis domain={[300,900]}/><Tooltip labelFormatter={dateLabel}/><Line dataKey="credit_score" stroke="#21835e" strokeWidth={3}/></LineChart></ResponsiveContainer></div>
        <h3>Recommendations</h3>{selectedCustomer.recommendations.map((r,i)=><p className="detail-rec" key={i}><strong>{r.title}:</strong> {r.description}</p>)}
      </section>}
    </>
  );

  const pages = {
    Dashboard: renderDashboard, "Credit Analysis": renderAnalysis,
    Recommendations: renderRecommendations, Simulator: renderSimulator,
    History: renderHistory, "Demo Customers": renderCustomers,
  };

  return <div className="app-shell">
    <aside className={`sidebar ${menuOpen ? "open" : ""}`}>
      <div className="brand"><div className="brand-mark"><TrendingUp/></div><div><strong>CrediWise</strong><small>Credit health companion</small></div><button className="close-nav" onClick={()=>setMenuOpen(false)}><X/></button></div>
      <span className="nav-caption">WORKSPACE</span>
      {nav.map(([label,Icon])=><button key={label} className={`nav-link ${page===label?"active":""}`} onClick={()=>{setPage(label);setMenuOpen(false);}}><Icon size={18}/>{label}</button>)}
      <div className="sidebar-footer"><span className="live-dot"/> Demo environment <small>Version 1.0 · Sample data</small></div>
    </aside>
    {menuOpen && <div className="overlay" onClick={()=>setMenuOpen(false)}/>}
    <main className="main">
      <header className="topbar"><button className="mobile-menu" onClick={()=>setMenuOpen(true)}><Menu/></button><span>Credit wellness workspace</span><div className="top-right"><span className="demo-pill">DEMO MODE</span><div className="avatar">CW</div></div></header>
      <div className="content">
        {error && <div className="notice error"><AlertCircle size={17}/>{error}<button onClick={()=>setError("")}><X size={15}/></button></div>}
        {notice && <div className="notice success"><CheckCircle2 size={17}/>{notice}<button onClick={()=>setNotice("")}><X size={15}/></button></div>}
        {pages[page]()}
        <footer>CrediWise is an educational prototype. It does not provide official credit scores or financial advice.</footer>
      </div>
    </main>
  </div>;
}

function PageTitle({title,subtitle,action}) { return <div className="page-title"><div><h1>{title}</h1><p>{subtitle}</p></div>{action}</div>; }
function PanelTitle({title,subtitle}) { return <div className="panel-title"><div><h3>{title}</h3><p>{subtitle}</p></div></div>; }
function Stat({icon:Icon,label,value,hint}) { return <div className="stat-card">{Icon && <div className="stat-icon"><Icon size={19}/></div>}<span>{label}</span><strong>{value}</strong>{hint && <small>{hint}</small>}</div>; }
function Status({value}) { const cls=value==="Healthy"||value==="Good"?"good":value==="Average"||value==="Needs Attention"?"warn":"bad"; return <span className={`status ${cls}`}>{value}</span>; }
function Priority({value}) { return <span className={`priority ${value.toLowerCase()}`}>{value} priority</span>; }
function Empty({text}) { return <div className="empty"><Database size={25}/><p>{text}</p></div>; }

export default App;
