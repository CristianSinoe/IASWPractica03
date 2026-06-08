function ErrorMessage({ message }) {
  return (
    <div className="status-card status-card--error" role="alert">
      <p>{message}</p>
    </div>
  );
}

export default ErrorMessage;
