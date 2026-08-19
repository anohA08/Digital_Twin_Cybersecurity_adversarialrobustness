import os
import logging

# Create the results folder if it doesn't exist
os.makedirs("results", exist_ok=True)

logging.basicConfig(
    filename="results/simulation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)