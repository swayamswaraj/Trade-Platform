import { useState } from "react";
import axios from "axios";
import EquityChart from "./components/EquityChart";
import TradeTable from "./components/TradeTable";

export default function App() {
  const [data, setData] = useState(null);
  const [strategy, setStrategy] = useState("rsi");

  const runStrategy = async () => {
    const res = await axios.get(`http://127.0.0.1:8000/run?strategy=${strategy}`);
    setData(res.data);
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>Trading Simulator</h1>

      <select value={strategy} onChange={(e) => setStrategy(e.target.value)}>
        <option value="rsi">RSI Strategy</option>
        <option value="macd">MACD Strategy</option>
        <option value="momentum">Momentum</option>
      </select>

      <button onClick={runStrategy}>Run Backtest</button>

      {data && (
        <>
          <EquityChart prices={data.prices} />
          <TradeTable trades={data.trades} />

          <div style={{marginTop: 20}}>
            <h2>P&L Summary (Real-Time)</h2>
            <p><b>Realized P&L:</b> {data.timeline.at(-1).realized.toFixed(2)}</p>
            <p><b>Unrealized P&L:</b> {data.timeline.at(-1).unrealized.toFixed(2)}</p>
            <p><b>Exposure:</b> {data.timeline.at(-1).exposure.toFixed(2)}</p>
            <p><b>Total Equity:</b> {data.timeline.at(-1).equity.toFixed(2)}</p>
          </div>
        </>
      )}

    </div>
  );
}