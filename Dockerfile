# https://hub.docker.com/layers/library/odoo/17.0/
FROM odoo:17.0
# Install pip, then requests as root
USER root
RUN sed -i 's|http://deb.debian.org/debian|http://archive.debian.org/debian|g' /etc/apt/sources.list \
	&& sed -i '/security.debian.org/d' /etc/apt/sources.list \
	&& apt-get update \
	&& apt-get install -y python3-pip \
	&& pip3 install requests \
	&& chsh -s /bin/bash odoo
USER odoo
