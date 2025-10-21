import time
import grpc
from concurrent import futures
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "pygen"))

import helloworld_pb2 as pb
import helloworld_pb2_grpc as rpc


class HelloServicer(rpc.HelloServiceServicer):
    def make_greeting(self, req):
        if req.lang == pb.Language.FR:
            return f"Bonjour {req.first_name} {req.last_name}"
        elif req.lang == pb.Language.EN:
            return f"Hello {req.first_name} {req.last_name}"
        elif req.lang == pb.Language.AR:
            return f"مرحبا {req.first_name} {req.last_name}"
        else:
            return f"Hello {req.first_name} {req.last_name}"

    def SayHello(self, request, context):
        message = self.make_greeting(request)
        return pb.HelloReply(message=message)

    def SayHelloStream(self, request, context):
        message = self.make_greeting(request)
        repeat = request.repeat if request.repeat > 0 else 10
        for i in range(repeat):
            yield pb.HelloReply(message=f"{message} ({i+1}/{repeat})")
            time.sleep(0.5)


def serve(port=50051):
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    rpc.add_HelloServiceServicer_to_server(HelloServicer(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"✅ gRPC server running on port {port} ...")

    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        print("\n Server stopped")
        server.stop(0)


if __name__ == "__main__":
    serve()
