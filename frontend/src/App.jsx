import { useEffect, useState } from "react";
import ErrorMessage from "./components/ErrorMessage";
import ImageUploader from "./components/ImageUploader";
import LoadingMessage from "./components/LoadingMessage";
import PredictionResult from "./components/PredictionResult";
import TopPredictions from "./components/TopPredictions";
import { predictShield } from "./services/predictionService";

const FILE_ERROR_MESSAGE = "El archivo seleccionado no es válido.";
const EMPTY_FILE_MESSAGE = "Selecciona una imagen antes de clasificar.";

function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState("");
  const [predictionResult, setPredictionResult] = useState(null);
  const [errorMessage, setErrorMessage] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    if (!selectedFile) {
      setPreviewUrl("");
      return undefined;
    }

    const objectUrl = URL.createObjectURL(selectedFile);
    setPreviewUrl(objectUrl);

    return () => URL.revokeObjectURL(objectUrl);
  }, [selectedFile]);

  const handleFileChange = ({ file, error }) => {
    setPredictionResult(null);

    if (error) {
      setSelectedFile(null);
      setErrorMessage(error);
      return;
    }

    setErrorMessage("");
    setSelectedFile(file);
  };

  const handleSubmit = async (event) => {
    event.preventDefault();

    if (!selectedFile) {
      setErrorMessage(EMPTY_FILE_MESSAGE);
      return;
    }

    setIsLoading(true);
    setErrorMessage("");
    setPredictionResult(null);

    try {
      const result = await predictShield(selectedFile);
      setPredictionResult(result);
    } catch (error) {
      const message = error instanceof Error ? error.message : FILE_ERROR_MESSAGE;
      setErrorMessage(message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-shell">
      <header className="hero">
        <p className="hero__eyebrow">Proyecto académico de inteligencia artificial</p>
        <h1>Clasificador de Escudos de la Premier League</h1>
        <p className="hero__description">
          Sube una imagen de un escudo y el sistema intentará identificar a qué
          equipo pertenece usando una red neuronal convolucional.
        </p>
      </header>

      <main className="layout">
        <section className="panel panel--form">
          <form className="prediction-form" onSubmit={handleSubmit}>
            <ImageUploader
              selectedFile={selectedFile}
              previewUrl={previewUrl}
              onFileChange={handleFileChange}
            />

            <button
              className="primary-button"
              type="submit"
              disabled={isLoading}
            >
              {isLoading ? "Analizando escudo..." : "Clasificar escudo"}
            </button>
          </form>

          {errorMessage ? <ErrorMessage message={errorMessage} /> : null}
          {isLoading ? <LoadingMessage /> : null}
        </section>

        <section className="panel panel--result">
          {predictionResult ? (
            <>
              <PredictionResult
                imageUrl={previewUrl}
                teamName={predictionResult.team_name}
                confidencePercentage={predictionResult.confidence_percentage}
              />
              <TopPredictions
                predictions={predictionResult.top_predictions}
              />
            </>
          ) : (
            <div className="placeholder-card">
              <h2>Resultado de la clasificación</h2>
              <p>
                Aquí verás el equipo predicho, la confianza del modelo y las
                tres opciones más probables una vez que subas una imagen.
              </p>
            </div>
          )}
        </section>
      </main>
    </div>
  );
}

export default App;
