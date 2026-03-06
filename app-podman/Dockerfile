FROM docker.io/library/nginx:alpine

# Instalar dependencias para generar contraseñas y certificados
RUN apk add --no-cache apache2-utils openssl

# Generamos el certificado x509 autofirmado (se creará en la propia imagen)
RUN mkdir -p /etc/ssl/private && \
    openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
    -keyout /etc/ssl/private/nginx.key \
    -out /etc/ssl/certs/nginx.crt \
    -subj "/C=ES/ST=Madrid/L=Madrid/O=Unir/OU=DevOps/CN=127.0.0.1"

# Generamos la contraseña de autenticación básica (.htpasswd)
RUN htpasswd -bc /etc/nginx/.htpasswd alumno password

# Copiar el archivo de configuración Nginx para asegurar SSL y basic auth
COPY default.conf /etc/nginx/conf.d/default.conf

# Copiar el contenido de la web a presentar
COPY index.html /usr/share/nginx/html/index.html

EXPOSE 80 443

CMD ["nginx", "-g", "daemon off;"]
