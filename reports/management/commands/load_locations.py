from django.core.management.base import BaseCommand

from reports.models import State, LGA
from reports.nigeria_locations import NIGERIA_LOCATIONS


class Command(BaseCommand):
    help = "Load Nigerian states and LGAs into the database."

    def handle(self, *args, **options):

        state_count = 0
        lga_count = 0

        for state_name, lga_names in NIGERIA_LOCATIONS.items():

            state, created = State.objects.get_or_create(
                name=state_name
            )

            if created:
                state_count += 1

            for lga_name in lga_names:

                _, created = LGA.objects.get_or_create(
                    state=state,
                    name=lga_name
                )

                if created:
                    lga_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully loaded {state_count} new states "
                f"and {lga_count} new LGAs."
            )
        )