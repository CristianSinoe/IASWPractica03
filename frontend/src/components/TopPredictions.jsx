function formatConfidence(confidence) {
  return `${(confidence * 100).toFixed(2)}%`;
}

function TopPredictions({ predictions }) {
  if (!predictions?.length) {
    return null;
  }

  return (
    <section className="top-predictions">
      <div className="top-predictions__header">
        <p className="section-kicker">Top 3 predicciones</p>
        <h2>Equipos más probables</h2>
      </div>

      <div className="top-predictions__grid">
        {predictions.map((prediction, index) => (
          <article className="prediction-chip" key={`${prediction.team}-${index}`}>
            <span className="prediction-chip__rank">#{index + 1}</span>
            <strong className="prediction-chip__team">{prediction.team}</strong>
            <span className="prediction-chip__confidence">
              {formatConfidence(prediction.confidence)}
            </span>
          </article>
        ))}
      </div>
    </section>
  );
}

export default TopPredictions;
