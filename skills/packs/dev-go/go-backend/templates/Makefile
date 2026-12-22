.PHONY: run dev build test test-integration vet lint fmt clean

# Settings come from .env, not from here.
BINARY := bin/server
MAIN := ./cmd/server

# Each recipe line is its own shell, so loading .env and running stay on one line.
run:
	set -a && . ./.env && set +a && go run $(MAIN)

# Restarts on change. Needs air: go install github.com/air-verse/air@latest
dev:
	air

build:
	go build -o $(BINARY) $(MAIN)

test:
	go test -count=1 ./...

test-integration:
	@test -n "$(TEST_DATABASE_URL)" || (echo "TEST_DATABASE_URL is required" >&2; exit 1)
	go test -tags integration -p=1 -count=1 ./...

vet:
	go vet ./...

lint: vet
	@test -z "$$(gofmt -l .)" || (echo "Not formatted:" >&2; gofmt -l . >&2; exit 1)

fmt:
	gofmt -w .

clean:
	rm -rf bin
