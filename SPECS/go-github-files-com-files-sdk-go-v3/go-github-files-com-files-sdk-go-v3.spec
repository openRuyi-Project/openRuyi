# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           files-sdk-go
%define go_import_path  github.com/Files-com/files-sdk-go/v3

Name:           go-github-files-com-files-sdk-go-v3
Version:        3.3.194
Release:        %autorelease
Summary:        Files.com API client for Go
License:        MIT
URL:            https://github.com/Files-com/files-sdk-go
#!RemoteAsset:  sha256:4eef71e11620dcb2c2b9db79af898b1657a59716250ed7653cc93236ff86491f
Source0:        https://github.com/Files-com/files-sdk-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# ignore: propagate errors from compiling ignore patterns
Patch2000:      2000-propagate-gitignore-errors.patch
# Log rendered messages with a constant format.
Patch2001:      2001-log-messages-literally.patch
# Keep the ZIP probe fixture running beyond warmup.
Patch2002:      2002-keep-zip-probe-fixture-beyond-warmup.patch
# Average ZIP decision fixtures over longer sample windows.
Patch2003:      2003-average-zip-probe-fixtures-over-longer-windows.patch

# openRuyi provides the upstream-supported FUSE 3 implementation.
BuildOption(check):  -tags=fuse3

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  pkgconfig(fuse3)
BuildRequires:  go(github.com/appscode/go-querystring)
BuildRequires:  go(github.com/bytedance/sonic/loader)
BuildRequires:  go(github.com/chilts/sid)
BuildRequires:  go(github.com/cloudwego/base64x)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/dnaeon/go-vcr)
BuildRequires:  go(github.com/dnaeon/go-vcr/cassette)
BuildRequires:  go(github.com/dnaeon/go-vcr/recorder)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/gabriel-vasile/mimetype)
BuildRequires:  go(github.com/gin-contrib/sse)
BuildRequires:  go(github.com/gin-gonic/gin)
BuildRequires:  go(github.com/go-playground/locales)
BuildRequires:  go(github.com/go-playground/universal-translator)
BuildRequires:  go(github.com/go-playground/validator/v10)
BuildRequires:  go(github.com/goccy/go-json)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/hashicorp/go-cleanhttp)
BuildRequires:  go(github.com/hashicorp/go-retryablehttp)
BuildRequires:  go(github.com/hashicorp/golang-lru/v2)
BuildRequires:  go(github.com/json-iterator/go)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/leodido/go-urn)
BuildRequires:  go(github.com/lpar/calendar)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/modern-go/concurrent)
BuildRequires:  go(github.com/modern-go/reflect2)
BuildRequires:  go(github.com/panjf2000/ants/v2)
BuildRequires:  go(github.com/pelletier/go-toml/v2)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/sabhiram/go-gitignore)
BuildRequires:  go(github.com/samber/lo)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/twitchyliquid64/golang-asm)
BuildRequires:  go(github.com/ugorji/go/codec)
BuildRequires:  go(github.com/winfsp/cgofuse)
BuildRequires:  go(golang.org/x/arch)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/semaphore)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/sys/unix)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/yaml.v2)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(moul.io/http2curl/v2)

Provides:       go(%{go_import_path}) = %{version}

%description
This SDK provides typed Go clients for the Files.com API, including file
transfer, account management, and workflow operations.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
