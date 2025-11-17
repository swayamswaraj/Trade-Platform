export default function TradeTable({ trades }) {
  return (
    <div>
      <h2>Executed Trades</h2>
      <table border="1">
        <thead>
          <tr>
            <th>Index</th>
            <th>Side</th>
            <th>Size</th>
            <th>Price</th>
          </tr>
        </thead>
        <tbody>
          {trades.map((t, i) => (
            <tr key={i}>
              <td>{t.idx}</td>
              <td>{t.side}</td>
              <td>{t.size}</td>
              <td>{t.price.toFixed(2)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}