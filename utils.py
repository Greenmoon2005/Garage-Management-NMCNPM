import os
import shutil
from datetime import datetime

def backup_database(db_name='garage_system.db'):
    if not os.path.exists('backups'):
        os.makedirs('backups')
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backups/garage_backup_{timestamp}.db"
    
    try:
        shutil.copy2(db_name, backup_name)
        return True, backup_name
    except Exception as e:
        return False, str(e)
