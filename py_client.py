# py_client.py

import grpc

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "pygen"))

import helloworld_pb2 as pb
import helloworld_pb2_grpc as rpc

def run_unary(addr, first, last, lang):
    with grpc.insecure_channel(addr) as ch:
        stub = rpc.HelloServiceStub(ch)
        req = pb.HelloRequest(first_name=first, last_name=last, lang=lang, repeat=0)
        resp = stub.SayHello(req)
        print("Unary response:", resp.message)

def run_stream(addr, first, last, lang, repeat):
    with grpc.insecure_channel(addr) as ch:
        stub = rpc.HelloServiceStub(ch)
        req = pb.HelloRequest(first_name=first, last_name=last, lang=lang, repeat=repeat)
        for resp in stub.SayHelloStream(req):
            print("Stream message:", resp.message)

if __name__ == "__main__":
    # Example usage:
    # python3 py_client.py localhost:50051 Aymen Aloui EN unary
    # python3 py_client.py 192.168.1.10:50051 Aymen Aloui FR stream 4
    addr = sys.argv[1]
    first = sys.argv[2]
    last = sys.argv[3]
    lang_str = sys.argv[4].upper()
    kind = sys.argv[5].lower()
    lang = pb.Language.EN
    if lang_str == "FR": lang = pb.Language.FR
    if lang_str == "AR": lang = pb.Language.AR
    if kind == "unary":
        run_unary(addr, first, last, lang)
    else:
        repeat = int(sys.argv[6]) if len(sys.argv) > 6 else 5
        run_stream(addr, first, last, lang, repeat)
