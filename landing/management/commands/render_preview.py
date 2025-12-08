from pathlib import Path

from django.core.management.base import BaseCommand
from django.template.loader import get_template
from django.test import RequestFactory

from landing.views import build_preview_context


class Command(BaseCommand):
    help = "Рендер статичного HTML предпросмотра лендинга без запуска сервера"

    def add_arguments(self, parser):
        parser.add_argument(
            "-o",
            "--output",
            default="dist/preview.html",
            help="Путь для сохранения статичного HTML (по умолчанию dist/preview.html)",
        )

    def handle(self, *args, **options):
        context = build_preview_context()
        request = RequestFactory().get("/preview/")
        html = get_template("landing/index.html").render(context, request=request)

        output_path = Path(options["output"])
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(html, encoding="utf-8")

        self.stdout.write(
            self.style.SUCCESS(
                f"Сохранён статичный предпросмотр лендинга: {output_path.resolve()}"
            )
        )
