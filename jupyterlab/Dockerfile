FROM quay.io/jupyter/base-notebook

USER root
RUN apt-get update && \
	apt-get install -y --no-install-recommends git && \
	apt-get clean && rm -rf /var/lib/apt/lists/*
USER ${NB_UID}

RUN pip install --no-cache-dir jupyter-collaboration jupyterlab jupyterlab-git
RUN mkdir -p /home/jovyan/notebooks

COPY header_identity_provider.py /home/jovyan/header_identity_provider.py
COPY jupyter_server_config.py /home/jovyan/.jupyter/jupyter_server_config.py


CMD ["start-notebook.sh", \
	"--ServerApp.token=''", \
	"--ServerApp.password=''", \
	"--ServerApp.allow_origin='*'", \
	"--ServerApp.base_url='/'", \
	"--ServerApp.disable_check_xsrf=True", \
	"--ServerApp.root_dir=/home/jovyan/notebooks", \
	"--NotebookApp.notebook_dir=/home/jovyan/notebooks"]