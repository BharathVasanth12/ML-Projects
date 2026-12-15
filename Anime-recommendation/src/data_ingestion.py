import pandas as pd
import os
from config.paths_config import CONFIG_PATH, RAW_DIR
from src.logger import logging
from exception import CustomException
from utils.common import read_yaml_file

class DataIngestion:
    def __init__(self, config):
        self.config = config['data_ingestion']
        self.bucket_name = self.config['bucket_name']
        self.bucket_file_names = self.config['bucket_file_name']
        
        os.makedirs(RAW_DIR, exist_ok=True)
    
    def download_csv_from_gcp(self):
        try:
            logging.info(f"Attempting to download {self.bucket_file_name} from GCP bucket {self.bucket_name}")
            
            client = storage.Client()
            bucket = client.bucket(self.bucket_name)
            
            for file in self.bucket_file_names:
                file_path = os.path.join(RAW_DIR, file)
                if file_path == 'animelist.csv':
                    blob = bucket.blob(file)
                    blob.download_to_filename(file_path)

                    pd.read_csv(file_path, nrows=500000).to_csv(file_path, index=False)
                    logging.info(f"Downloaded and truncated {file} to 500000 rows for testing.")
                else:
                    blob = bucket.blob(file)
                    blob.download_to_filename(file_path)
            logging.info(f"Successfully downloaded {self.bucket_file_names} from GCP bucket {self.bucket_name}")
        except Exception as e:
            logging.error(f"Error downloading file from GCP: {str(e)}")
            raise CustomException(e, sys)

    def run(self):
        try:
            self.download_csv_from_gcp()
        except Exception as e:
            logging.error(f"Error in data ingestion: {str(e)}")
            raise CustomException(e, sys)
        
if __name__ == "__main__":
    try:
        config = read_yaml_file(CONFIG_PATH)
        data_ingestion = DataIngestion(config)
        data_ingestion.run()
    except Exception as e:
        logging.error(f"Error in main execution: {str(e)}")
        raise CustomException(e, sys)