from dateutil.relativedelta import relativedelta
from django.core.management.base import BaseCommand
from django.utils import timezone

from technicians.models import TechnicianLocation


class Command(BaseCommand):
    help = "Altı takvim ayından eski teknisyen konum noktalarını siler."

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run", action="store_true", help="Yalnızca silinecek kayıt sayısını gösterir."
        )

    def handle(self, *args, **options):
        cutoff = timezone.localtime() - relativedelta(months=6)
        locations = TechnicianLocation.objects.filter(created_at__lt=cutoff)
        if options["dry_run"]:
            self.stdout.write(f"{cutoff.isoformat()} öncesinde silinecek konum: {locations.count()}")
            return

        deleted, _ = locations.delete()
        self.stdout.write(f"{cutoff.isoformat()} öncesinde silinen konum: {deleted}")
