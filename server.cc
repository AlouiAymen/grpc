#include <grpcpp/grpcpp.h>
#include "helloworld.pb.h"
#include "helloworld.grpc.pb.h"
#include <iostream>

using grpc::Channel;
using grpc::ClientContext;
using grpc::Status;
using grpc::ClientReader;
using helloworld::HelloRequest;
using helloworld::HelloReply;
using helloworld::HelloService;

class HelloClient {
public:
    HelloClient(std::shared_ptr<Channel> channel) : stub_(HelloService::NewStub(channel)) {}

    void SayHello(const std::string& first_name, const std::string& last_name) {
        HelloRequest request;
        request.set_first_name(first_name);
        request.set_last_name(last_name);

        HelloReply reply;
        ClientContext context;

        Status status = stub_->SayHello(&context, request, &reply);
        if (status.ok()) {
            std::cout << reply.message() << std::endl;
        } else {
            std::cerr << "RPC failed" << std::endl;
        }
    }

    void SayHelloStream(const std::string& first_name, const std::string& last_name, int repeat) {
        HelloRequest request;
        request.set_first_name(first_name);
        request.set_last_name(last_name);
        request.set_repeat(repeat);

        ClientContext context;
        HelloReply reply;
        std::unique_ptr<ClientReader<HelloReply>> reader(stub_->SayHelloStream(&context, request));

        while (reader->Read(&reply)) {
            std::cout << reply.message() << std::endl;
        }
        Status status = reader->Finish();
        if (!status.ok()) std::cerr << "Streaming RPC failed" << std::endl;
    }

private:
    std::unique_ptr<HelloService::Stub> stub_;
};

int main() {
    HelloClient client(grpc::CreateChannel("localhost:50051", grpc::InsecureChannelCredentials()));

    client.SayHello("Aymen", "Aloui");
    client.SayHelloStream("Aymen", "Aloui", 5);

    return 0;
}
