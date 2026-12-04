# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gguf-parser-go
%define go_import_path  github.com/gpustack/gguf-parser-go

Name:           go-github-gpustack-gguf-parser-go
Version:        0.24.0
Release:        %autorelease
Summary:        Go library for github.com/gpustack/gguf-parser-go
License:        MIT
URL:            https://github.com/gpustack/gguf-parser-go
#!RemoteAsset:  sha256:d5b6bc6c8dd00fe41a50f80642e76a442cfc2e275844614fc2bd755c8441047a
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# cmd/gguf-parser passes non-constant format string to SetTitle; skipped tests perform live HTTP fetches to HuggingFace/ModelScope/Ollama.
BuildOption(check):  -vet=off -skip '^TestGGUFFile_Architecture$|^TestGGUFFile_EstimateLLaMACppRun|^TestGGUFFile_EstimateStableDiffusionRun$|^TestGGUFFile_Metadata$|^TestGGUFFile_Tokenizer$|^TestGGUFFile_extractFileType$|^TestParseGGUFFileRemote$|^TestParseGGUFFileFromHuggingFace$|^TestParseGGUFFileFromModelScope$|^TestParseGGUFFileFromOllama$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/henvic/httpretty)
BuildRequires:  go(github.com/jedib0t/go-pretty/v6)
BuildRequires:  go(github.com/json-iterator/go)
BuildRequires:  go(github.com/smallnest/ringbuffer)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/urfave/cli/v2)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gonum.org/v1/gonum)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/davecgh/go-spew)
Requires:       go(github.com/henvic/httpretty)
Requires:       go(github.com/jedib0t/go-pretty/v6)
Requires:       go(github.com/json-iterator/go)
Requires:       go(github.com/smallnest/ringbuffer)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/urfave/cli/v2)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/tools)
Requires:       go(gonum.org/v1/gonum)

%description
This package provides the Go library source for github.com/gpustack/gguf-parser-go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
