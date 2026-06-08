const ALLOWED_TYPES = ["image/jpeg", "image/png", "image/webp"];

function ImageUploader({ selectedFile, previewUrl, onFileChange }) {
  const handleChange = (event) => {
    const file = event.target.files?.[0] ?? null;

    if (!file) {
      onFileChange({ file: null, error: "" });
      return;
    }

    if (!ALLOWED_TYPES.includes(file.type)) {
      onFileChange({
        file: null,
        error: "El archivo seleccionado no es válido.",
      });
      return;
    }

    onFileChange({ file, error: "" });
  };

  return (
    <div className="uploader">
      <label className="uploader__label" htmlFor="shield-image">
        Imagen del escudo
      </label>

      <label className="uploader__dropzone" htmlFor="shield-image">
        <span className="uploader__icon">⚽</span>
        <span className="uploader__title">Selecciona una imagen</span>
        <span className="uploader__hint">
          Formatos permitidos: JPG, JPEG, PNG y WEBP
        </span>
      </label>

      <input
        id="shield-image"
        className="uploader__input"
        type="file"
        accept=".jpg,.jpeg,.png,.webp,image/jpeg,image/png,image/webp"
        onChange={handleChange}
      />

      <div className="uploader__meta">
        <span className="uploader__filename">
          {selectedFile ? selectedFile.name : "Ningún archivo seleccionado"}
        </span>
      </div>

      {previewUrl ? (
        <div className="preview-card">
          <img
            className="preview-card__image"
            src={previewUrl}
            alt="Vista previa del escudo seleccionado"
          />
        </div>
      ) : null}
    </div>
  );
}

export default ImageUploader;
