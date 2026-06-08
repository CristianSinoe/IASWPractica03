function PredictionResult({ imageUrl, teamName, confidencePercentage }) {
  return (
    <article className="result-card">
      <div className="result-card__header">
        <p className="section-kicker">Resultado principal</p>
        <h2>{teamName}</h2>
      </div>

      <div className="result-card__content">
        {imageUrl ? (
          <img
            className="result-card__image"
            src={imageUrl}
            alt={`Escudo analizado de ${teamName}`}
          />
        ) : null}

        <div className="result-card__summary">
          <p className="result-card__message">
            El modelo predice que el escudo pertenece a: <strong>{teamName}</strong>
          </p>

          <div className="result-card__metric">
            <span className="result-card__metric-label">Confianza estimada</span>
            <strong className="result-card__metric-value">
              {confidencePercentage}
            </strong>
          </div>
        </div>
      </div>
    </article>
  );
}

export default PredictionResult;
