import json
import re  # serial_re_items (muy util)
from pathlib import Path

from esptool.cmds import detect_chip
from esptool.logger import (
    log,  # solo se usa en esptool_esp_detection (Simplificar = Buscar)
)
from serial.tools import list_ports  # solo linux (por ahora)

from logs.log_master import LogMaster  #LogMaster porpio


def esptool_esp_detection(port): # silencia autoprocess esptool terminal
    log.set_verbosity("silent")

    try:
        with detect_chip(port) as esp:
            return esp.CHIP_NAME

    finally:
        log.set_verbosity("auto")

def serial_re_items(port_hwid): # trasnforma port_hwid --> python list
    
    try:
        vid = re.search(r"VID:PID=([^\s]+)", port_hwid).group(1)
        serial = re.search(r"SER=([^\s]+)", port_hwid).group(1)
        location = re.search(r"LOCATION=([^\s]+)", port_hwid).group(1)
        
        return vid, serial, location
    
    except AttributeError:
        return "N/A", "N/A", "N/A"

def node_id_json(): # verificador json id
    
    logger = LogMaster()
    
    ROUTE_PATH = (Path(__file__).resolve().parent.parent.parent)
    ROUTE_NODES = ROUTE_PATH / "nodes" / "local" / "nodes_id.json"
    
    SHORT_ROUTE_NODES = "/" + ROUTE_NODES.relative_to(ROUTE_PATH.parent).as_posix()
    
    try: 
        if ROUTE_NODES.exists():
                logger.log("info","local","config","Nodes_id.json correctly loaded"),
                logger.log("info","local","config",f"ROUTE: {SHORT_ROUTE_NODES}")
                
    except FileNotFoundError:
                logger.log("error","system","nodes","JSON not found")

def detect_nodes():# logger + funciones de nodos / python dicc
    
    logger = LogMaster()

    logger.log("debug","system","nodes","Searching nodes...")
    
    ports = list_ports.comports()
    device_found = False
    
    ROUTE_PATH = (Path(__file__).resolve().parent.parent.parent)
    ROUTE_NODES = ROUTE_PATH / "nodes" / "local" / "nodes_id.json"
    
    with ROUTE_NODES.open("r", encoding="utf-8") as file:
        nodes = json.load(file)
        
    for port in ports:
        if port.description != "n/a" and port.hwid != "n/a":
            device_found = True
            
            vid, serial, location = serial_re_items(port.hwid)
            
            if not nodes or serial not in nodes:
                node_id = "NONE"

            else:
                node_id = nodes[serial]["node_id"]
                    
            chip_name = esptool_esp_detection(port.device)
            logger.log("debug", "system", "nodes","Device detected... ")
            logger.log("info", "system", "nodes","====================")
            logger.log("debug", "system", "nodes",f"PORT:           {port.device}")
            logger.log("debug", "system", "nodes",f"DESCRIPTION:    {port.description}")
            logger.log("debug", "system", "nodes",f"VID_PID:        {vid}")
            logger.log("debug", "system", "nodes",f"SERIAL:         {serial}")
            logger.log("debug", "system", "nodes",f"LOCATION:       {location}")
            logger.log("debug", "system", "nodes",f"CHIP_NAME:      {chip_name}")
            logger.log("debug", "system", "nodes",f"NODE_ID:        {node_id}")
            logger.log("info", "system", "nodes","====================")
            
            json_node = {
                    "node_id": node_id,
                    "port": port.device,
                    "descrip": port.description,
                    "vid_pid": vid,
                    "location": location,
                    "chip name": chip_name,
                    }
            
            return serial, json_node
            
    if not device_found: 
            logger.log("debug", "system", "nodes","No device connected or detected... ")
            return None
        
def create_json_nodes(): # json limpio de "detect_nodes" guardado
    
    ROUTE_PATH = Path(__file__).resolve().parent.parent.parent
    ROUTE_NODES = ROUTE_PATH / "nodes" / "local" / "nodes_id.json"
    
    result = detect_nodes()
    
    if result is None:
        return
    
    serial, json_node = result

    with ROUTE_NODES.open("r", encoding="utf-8") as file:
        nodes = json.load(file)

    nodes[serial] = json_node

    with ROUTE_NODES.open("w", encoding="utf-8") as file:
        json.dump(nodes, file, indent=4)
    
def run_detect_nodes(): # orquestador y simplicidad
    
    node_id_json()
    create_json_nodes()

# TEST manuales de novato (yo)
if __name__ == "__main__":
    
    run_detect_nodes()

