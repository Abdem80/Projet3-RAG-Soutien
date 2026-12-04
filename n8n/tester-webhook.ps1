# Envoie les 25 questions de questions-notes-techniques.md au webhook de la version B
# et enregistre les réponses, les passages retrouvés et la durée dans un fichier JSON.
# Usage : .\n8n\tester-webhook.ps1 -Repo . -Out resultats\version-b\essai.json
# (n8n démarré, workflows publiés, indexation lancée)
param([string]$Repo = '.', [Parameter(Mandatory)][string]$Out)
$lines = Get-Content (Join-Path $Repo 'questions-notes-techniques.md') -Encoding UTF8 | Where-Object { $_ -match '^\| \d\d \|' }
$res = @()
foreach ($l in $lines) {
  $c = $l.Trim('|').Split('|') | ForEach-Object { $_.Trim() }
  $body = [Text.Encoding]::UTF8.GetBytes((@{ question = $c[2] } | ConvertTo-Json))
  $sw = [Diagnostics.Stopwatch]::StartNew()
  try { $r = Invoke-RestMethod http://localhost:5678/webhook/assistant-tests -Method Post -ContentType 'application/json; charset=utf-8' -Body $body -TimeoutSec 300 }
  catch { $r = @{ reponse = 'ERREUR: ' + $_.Exception.Message; passages = @() } }
  $sw.Stop()
  $res += [pscustomobject]@{
    no = $c[0]; type = $c[1]; question = $c[2]; attendu = $c[3]; source_attendue = $c[4]
    reponse = $r.reponse; passages = ($r.passages | ForEach-Object { "$($_.rang):$($_.source):$($_.score)" }) -join ' ; '
    duree_s = [math]::Round($sw.Elapsed.TotalSeconds, 1)
  }
  Write-Host "$($c[0]) ok ($([math]::Round($sw.Elapsed.TotalSeconds,1)) s)"
}
$res | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 $Out
