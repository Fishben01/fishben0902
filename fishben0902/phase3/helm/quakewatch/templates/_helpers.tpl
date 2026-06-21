{{- define "quakewatch.name" -}}
{{ .Values.app.name }}
{{- end }}

{{- define "quakewatch.fullname" -}}
{{ .Release.Name }}-{{ .Values.app.name }}
{{- end }}
