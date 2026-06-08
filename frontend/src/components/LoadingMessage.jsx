function LoadingMessage() {
  return (
    <div className="status-card status-card--loading" role="status">
      <div className="status-card__spinner" aria-hidden="true" />
      <p>Analizando escudo...</p>
    </div>
  );
}

export default LoadingMessage;
