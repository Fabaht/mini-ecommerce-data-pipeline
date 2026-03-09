import subprocess
import time
import logging

logging.basicConfig(filename="logs/pipeline.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

start = time.time()

logging.info("Starting pipeline...")

logging.info("Running Extract...")
try:
    subprocess.run(["python", "scripts/extract.py"], check=True)
except Exception as e:
    logging.error(f"Extracting step failed: {e}")
    raise

logging.info("Running Transform...")
try:
    subprocess.run(["python", "scripts/transform.py"])
except Exception as e:
    logging.error(f"Transforming step failed: {e}")
    raise

logging.info("Running Load...")
try:
    subprocess.run(["python", "scripts/load.py"])
except Exception as e:
    logging.error(f"Loading step failed: {e}")
    raise

end = time.time()
logging.info("Pipeline completed!")
logging.info(f"Pipeline runtime: {round(end-start, 2)} seconds")
