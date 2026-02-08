
import asyncio
import logging
import csv
import os
import time
from datetime import datetime, timezone
from asyncua import Client

# Configuration
URL = "opc.tcp://127.0.0.1:4840/freeopcua/server/"
NAMESPACE_URI = "http://examples.freeopcua.github.io"
INTERVAL = 60 # Seconds (set to 5 for testing, 60 for production)
LOG_DIR = "logs"

async def main():
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger("OPC-UA-Client")
    
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)

    client = Client(url=URL)
    
    try:
        await client.connect()
        logger.info(f"Connected to {URL}")
        
        # Find namespace index
        idx = await client.get_namespace_index(NAMESPACE_URI)
        logger.info(f"Namespace index: {idx}")
        
        # Get Objects node
        objects = client.nodes.objects
        
        # Find Simulation object
        # We know the path is Objects -> Simulation -> Tag[1-10]
        # Browse to find Simulation object or construct nodeid if known
        # Browsing is safer
        
        # Browse Objects folder to find our Simulation object
        objects = client.nodes.objects
        children = await objects.get_children()
        simulation_obj = None
        for child in children:
            name = await child.read_browse_name()
            if name.Name == "Simulation" and name.NamespaceIndex == idx:
                simulation_obj = child
                break
        
        if not simulation_obj:
            logger.error("Simulation object not found!")
            # Try constructing NodeId manually if browse fails, but logging children helps.
            # Using string nodeid as defined in server usually works: ns=2;s=Simulation (if string) or i=Id (if int)
            # Server code: await server.nodes.objects.add_object(idx, "Simulation") -> likely numeric or string depending on implementation.
            # Let's try to get it by path which is safer if we know structure.
            # Root -> Objects -> Simulation
            r = await client.nodes.root.get_child(["0:Objects", f"{idx}:Simulation"])
            simulation_obj = r

        logger.info(f"Found Simulation Object: {simulation_obj}")
        
        tags = []
        for i in range(1, 11):
            # Server code: await myobj.add_variable(idx, tag_name, 0.0)
            # Path relative to Simulation object
            tag_node = await simulation_obj.get_child(f"{idx}:Tag{i}")
            tags.append(tag_node)
            # logger.info(f"Found Tag{i}: {tag_node}")
            
        logger.info("Starting data logging loop...")
        
        while True:
            now = datetime.now()
            utc_now = datetime.now(timezone.utc)
            
            # File name based on hour: OPC_Log_YYYY-MM-DD_HH.csv
            filename = f"OPC_Log_{now.strftime('%Y-%m-%d_%H')}.csv"
            filepath = os.path.join(LOG_DIR, filename)
            
            file_exists = os.path.isfile(filepath)
            
            values = []
            for tag in tags:
                val = await tag.read_value()
                values.append(val)
            
            # Prepare row: Timestamp (24hr), Timestamp (epoch), Tag1...Tag10
            row = [
                now.strftime("%Y-%m-%d %H:%M:%S"),
                int(utc_now.timestamp()),
                *values
            ]
            
            with open(filepath, 'a', newline='') as f:
                writer = csv.writer(f)
                if not file_exists:
                    # Write header
                    header = ["Timestamp", "Epoch", "Tag1", "Tag2", "Tag3", "Tag4", "Tag5", "Tag6", "Tag7", "Tag8", "Tag9", "Tag10"]
                    writer.writerow(header)
                
                writer.writerow(row)
                
            logger.info(f"Logged data to {filename}: {row}")
            
            await asyncio.sleep(INTERVAL)

    except Exception as e:
        logger.error(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())
