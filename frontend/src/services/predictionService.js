export const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8001";

function mapErrorMessage(status) {
  if (status === 400) {
    return "El archivo seleccionado no es válido.";
  }

  if (status === 503) {
    return "El backend aún no tiene un modelo disponible para clasificar.";
  }

  if (status >= 500) {
    return "Ocurrió un error al procesar la imagen.";
  }

  return "No se pudo completar la clasificación.";
}

export async function predictShield(file) {
  const formData = new FormData();
  formData.append("file", file);

  let response;

  try {
    response = await fetch(`${API_BASE_URL}/api/predict`, {
      method: "POST",
      body: formData,
    });
  } catch (error) {
    throw new Error("No se pudo conectar con el servidor.");
  }

  if (!response.ok) {
    let backendDetail = "";

    try {
      const payload = await response.json();
      backendDetail = payload?.detail ?? "";
    } catch (error) {
      backendDetail = "";
    }

    if (response.status === 400 && backendDetail.toLowerCase().includes("empty")) {
      throw new Error("Selecciona una imagen antes de clasificar.");
    }

    throw new Error(mapErrorMessage(response.status));
  }

  return response.json();
}
