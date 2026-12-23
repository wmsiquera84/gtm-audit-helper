# GTM Audit Helper

A lightweight, open-source Python CLI tool designed to quickly audit exported Google Tag Manager (GTM) container JSON files. It helps digital analysts, SEO specialists, and developers identify common tracking misconfigurations, paused tags, and potential performance bottlenecks.

## Features

- **Container Overview:** Counts total tags, triggers, variables, and built-in variables.
- **Paused Tags Detection:** Lists all paused tags that might be cluttering the container.
- **Custom HTML Audit:** Flags Custom HTML tags for manual review (security and Core Web Vitals/page speed impact).
- **Zero Dependencies:** Uses only Python's standard library (`json`, `sys`, `pathlib`).

## How to Use

1. Export your GTM container as a JSON file (**Admin > Export Container** in Google Tag Manager).
2. Run the audit script from your terminal:

```bash
python audit_gtm.py path/to/your-container.json

```

## Example Output

```text
=== GTM Container Audit ===
Container: GTM-XXXXXX
Total Tags: 24 (Paused: 3)
Total Triggers: 15
Total Variables: 12

[!] Custom HTML Tags to Review (4):
  - Legacy Facebook Pixel Script
  - Hotjar Custom Snippet
...
```

## Roadmap

- [ ] Detect unused triggers and variables
- [ ] Export findings to Markdown/CSV report
- [ ] Check for deprecated Universal Analytics (UA) tags

## Contributing

Contributions, issues, and feature requests are welcome! Feel free to open an issue or submit a pull request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
