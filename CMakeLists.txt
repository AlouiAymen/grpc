cmake_minimum_required(VERSION 3.10)
project(helloworld)

set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Inclure Protobuf
find_package(Protobuf REQUIRED)
include_directories(${Protobuf_INCLUDE_DIRS} proto)

# Fichiers générés
set(PROTO_SRCS proto/helloworld.pb.cc proto/helloworld.grpc.pb.cc)
set(PROTO_HDRS proto/helloworld.pb.h proto/helloworld.grpc.pb.h)

# Serveur
add_executable(server server.cc ${PROTO_SRCS} ${PROTO_HDRS})
target_link_libraries(server grpc++ protobuf pthread)

# Client
add_executable(client client.cc ${PROTO_SRCS} ${PROTO_HDRS})
target_link_libraries(client grpc++ protobuf pthread)
