# Prépare la version B pour la démonstration (à lancer 10 minutes avant : l'indexation des 29 documents prend plusieurs minutes).
# Usage, depuis le dossier du projet : .\n8n\preparer-demo.ps1
# 1. démarre n8n si besoin  2. vérifie Ollama  3. réindexe le corpus
# 4. pose une question de réchauffement (charge les modèles en mémoire)
$ErrorActionPreference = 'Stop'
$racine = Split-Path $PSScriptRoot -Parent

function Etape($texte) { Write-Host "`n== $texte" -ForegroundColor Cyan }

Etape 'Docker et n8n'
try { docker info --format '{{.ServerVersion}}' | Out-Null } catch { throw 'Docker ne répond pas : ouvre Docker Desktop puis relance ce script.' }
docker compose -f (Join-Path $racine 'n8n\docker-compose.yml') up -d | Out-Null
$ok = $false
for ($i = 0; $i -lt 30; $i++) {
  try { if ((Invoke-WebRequest http://localhost:5678/healthz -UseBasicParsing -TimeoutSec 3).StatusCode -eq 200) { $ok = $true; break } } catch {}
  Start-Sleep 3
}
if (-not $ok) { throw 'n8n ne répond pas sur http://localhost:5678.' }
Write-Host 'n8n répond.'

Etape 'Ollama'
try { $v = (Invoke-RestMethod http://localhost:11434/api/version -TimeoutSec 5).version; Write-Host "Ollama $v répond." }
catch { throw 'Ollama ne répond pas : lance l''application Ollama puis relance ce script.' }

Etape 'Documents'
$nb = (Get-ChildItem (Join-Path $racine 'corpus\texte') -File -Include *.txt, *.md -Recurse -ErrorAction SilentlyContinue).Count
if ($nb -eq 0) { throw 'Aucun document dans corpus\texte.' }
Write-Host "$nb document(s) trouvé(s). Indexation en cours (plusieurs minutes, ne rien fermer)..."
$sw0 = [Diagnostics.Stopwatch]::StartNew()
$r = Invoke-RestMethod http://localhost:5678/webhook/indexer-corpus -TimeoutSec 1200
Write-Host ("Durée de l'indexation : {0:N0} s" -f $sw0.Elapsed.TotalSeconds)
Write-Host "Indexation : $($r.documents) document(s), $($r.passages) passage(s)."

Etape 'Réchauffement des modèles'
$q = [Text.Encoding]::UTF8.GetBytes('{"question":"Quel script a servi à importer les artistes dans CouchDB ?"}')
$sw = [Diagnostics.Stopwatch]::StartNew()
$rep = Invoke-RestMethod http://localhost:5678/webhook/assistant-tests -Method Post -ContentType 'application/json; charset=utf-8' -Body $q -TimeoutSec 180
Write-Host ("Réponse en {0:N1} s : {1}" -f $sw.Elapsed.TotalSeconds, ($rep.reponse -replace "`n", ' '))

Etape 'Prêt'
Write-Host 'Formulaire : http://localhost:5678/form/assistant  (à ouvrir dans Edge ou Chrome)'
Write-Host 'Workflows  : http://localhost:5678'
Write-Host 'Les modèles restent chargés environ 5 minutes sans question.'
