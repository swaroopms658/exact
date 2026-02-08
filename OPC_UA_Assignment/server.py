
import asyncio
import logging
import random
from asyncua import Server, ua

async def main():
    # Setup logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger("OPC-UA-Server")

    # init server
    server = Server()
    server.set_endpoint("opc.tcp://0.0.0.0:4840/freeopcua/server/")
    server.set_server_name("FreeOpcUa Example Server")

    await server.init()

    # setup our own namespace
    uri = "http://examples.freeopcua.github.io"
    idx = await server.register_namespace(uri)

    # populating our address space
    myobj = await server.nodes.objects.add_object(idx, "Simulation")
    
    tags = []
    for i in range(1, 11):
        tag_name = f"Tag{i}"
        tag = await myobj.add_variable(idx, tag_name, 0.0)
        await tag.set_writable() # Set writable by clients if needed
        tags.append(tag)
        logger.info(f"Created {tag_name} with NodeId: {tag.nodeid}")

    logger.info("Starting Server!")
    async with server:
        while True:
            await asyncio.sleep(1)
            # Update values
            for i, tag in enumerate(tags):
                # Simulate some data, e.g., random value or sine wave
                new_val = random.uniform(i * 10, (i + 1) * 10)
                await tag.write_value(new_val)
                # logger.debug(f"Updated Tag{i+1} to {new_val}")

if __name__ == "__main__":
    asyncio.run(main())
