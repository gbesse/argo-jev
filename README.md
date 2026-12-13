# argo-jev

## Français

WorkflowTemplate Kubernetes avec sorties typées pour les branches Argo.

Créez le Secret Kubernetes `jev-credentials` avec la clé `api-key`, appliquez le template et utilisez les sorties `route` et `probability`.

## English

Kubernetes WorkflowTemplate with typed outputs for Argo branches.

Create Kubernetes Secret `jev-credentials` with key `api-key`; apply `workflowtemplate.yaml`; call template `jev-semantic-gate` with `content`, `question`, `threshold`. Read output parameters `route` and `probability` in later DAG/steps. The template is not itself a full workflow submission.

## Español

WorkflowTemplate de Kubernetes con salidas tipadas para las ramas de Argo.

Cree el Secret de Kubernetes `jev-credentials` con la clave `api-key`, aplique la plantilla y use las salidas `route` y `probability`.

## Contract / Contrat / Contrato

`yes`, `no`, `review`, `failure`; threshold default `0.8`. `review` is a real undecided state. Empty or oversized input becomes `review`; transport or invalid-response errors become `failure`. The shared client caps input at 32 KiB, response at 100 KiB, timeout at 10 s and calls at 10,000 per process; YAML templates enforce their own input and response bounds. No raw input is logged by this project. User data goes to the TypeSafe Jev API.

FR : `review` exige une revue humaine ; `failure` signale une erreur. Le contenu est envoyé à l’API TypeSafe Jev.

ES: `review` requiere revisión humana; `failure` indica un error. El contenido se envía a la API TypeSafe Jev.

## TLS / TLS / TLS

FR : si votre installation Python ne trouve pas les certificats racines, définissez `SSL_CERT_FILE` vers un bundle CA valide (par exemple `certifi.where()`). Ne désactivez pas la vérification TLS.

EN: if Python cannot find root certificates, set `SSL_CERT_FILE` to a valid CA bundle (for example `certifi.where()`). Keep TLS verification enabled.

ES: si Python no encuentra los certificados raíz, defina `SSL_CERT_FILE` con un paquete CA válido (por ejemplo `certifi.where()`). Mantenga activa la verificación TLS.

## Development / Développement / Desarrollo

`python -m unittest discover -p "test_*.py" -v`

Platform / Plateforme / Plataforma: [Argo Workflows documentation](https://argo-workflows.readthedocs.io/en/release-3.4/walk-through/conditionals/).

MIT license. Community project; not an official Argo Workflows integration.


## Mise à jour / Update / Actualización

Le script Argo vérifie la taille de la réponse avant son décodage, y compris pour un JSON suivi d’espaces.

Check the Argo response byte limit before decoding.

Comprobar el límite de bytes de la respuesta Argo antes de decodificar.
