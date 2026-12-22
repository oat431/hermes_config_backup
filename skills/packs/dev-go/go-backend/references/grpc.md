# gRPC next to REST

From a working setup on Windows 11 with Go 1.25, protoc 35.1 and grpc 1.83.

## protoc without a package manager

Downloading a program needs Panomete's yes. Take the official zip from the `protocolbuffers/protobuf` releases on GitHub:

```bash
VER=<version, without the v>
mkdir -p tools/protoc
curl -fL -o tools/protoc.zip \
  "https://github.com/protocolbuffers/protobuf/releases/download/v${VER}/protoc-${VER}-win64.zip"
unzip -oq tools/protoc.zip -d tools/protoc && rm tools/protoc.zip
tools/protoc/bin/protoc --version

go install google.golang.org/protobuf/cmd/protoc-gen-go@latest
go install google.golang.org/grpc/cmd/protoc-gen-go-grpc@latest
go install github.com/fullstorydev/grpcurl/cmd/grpcurl@latest
```

`tools/` goes into `.gitignore` and `.dockerignore`. The folder `$(go env GOPATH)/bin` must be on the PATH.

## Generate

In the proto file: `option go_package = "github.com/<owner>/<repo>/gen/userservice/v1;userservicev1";`

```makefile
PROTOC ?= tools/protoc/bin/protoc
MODULE := github.com/<owner>/<repo>

gen-proto:
	rm -rf gen
	$(PROTOC) --go_out=. --go_opt=module=$(MODULE) \
	          --go-grpc_out=. --go-grpc_opt=module=$(MODULE) \
	          proto/user_service/v1/user_service.proto
```

Use `module=`, not `paths=source_relative`. The second follows the source folders, so the files land in `gen/proto/user_service/v1/` and no longer match `go_package`.

Commit the generated code, so nobody needs protoc to build. After a module rename: change `go.mod`, the imports, `go_package` and `MODULE`, then run it again.

## Server

```go
srv := grpc.NewServer(grpc.UnaryInterceptor(authInterceptor(tokens)))
userservicev1.RegisterUserServiceServer(srv, grpcapi.NewServer(users))
reflection.Register(srv) // grpcurl needs this to list the services
```

The interceptor reads `authorization` from `metadata.FromIncomingContext(ctx)`, removes `Bearer `, calls the same `Verify` as REST, and answers `status.Error(codes.Unauthenticated, …)`. A public method, such as sign-up, is an explicit list.

Reflection shows the whole API. Leave it off, or behind sign-in, on a public address.

`GracefulStop` waits for calls to finish and can wait forever:

```go
done := make(chan struct{})
go func() { srv.GracefulStop(); close(done) }()
select {
case <-done:
case <-time.After(5 * time.Second):
	srv.Stop()
}
```

Order with REST: HTTP shutdown, this, cancel the worker, close the database.

## Tests without a network

```go
lis := bufconn.Listen(1 << 20)
go func() { _ = srv.Serve(lis) }()
t.Cleanup(srv.Stop)

conn, err := grpc.NewClient("passthrough:///bufnet",
	grpc.WithContextDialer(func(ctx context.Context, _ string) (net.Conn, error) {
		return lis.DialContext(ctx)
	}),
	grpc.WithTransportCredentials(insecure.NewCredentials()))
```

Send a token with `metadata.AppendToOutgoingContext(ctx, "authorization", "Bearer "+token)`. Compare `status.Code(err)` with `NotFound`, `Unauthenticated`, `InvalidArgument` and `AlreadyExists`.

## Check it live

```bash
grpcurl -plaintext localhost:50051 list
grpcurl -plaintext -H "authorization: Bearer $TOKEN" \
  -d '{"id":"…"}' localhost:50051 userservice.v1.UserService/GetUser
```

The same call without the header must give `Unauthenticated`.
