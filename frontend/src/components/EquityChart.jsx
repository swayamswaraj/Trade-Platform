export default function EquityChart({ prices }) {
  return (
    <div>
      <h2>Price Chart</h2>
      <pre>{JSON.stringify(prices.slice(0, 20), null, 2)}...</pre>
    </div>
  );
}