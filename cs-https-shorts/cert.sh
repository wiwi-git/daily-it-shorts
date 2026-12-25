openssl req -x509 -nodes \
  -newkey rsa:3072 -days 1 \
  -subj "/CN=localhost" \
  -keyout key.pem -out cert.pem \
  -addext \
  "subjectAltName=DNS:localhost"
