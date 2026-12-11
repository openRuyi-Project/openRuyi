# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-proton-api
%define go_import_path  github.com/rclone/go-proton-api

Name:           go-github-rclone-go-proton-api
Version:        1.0.4
Release:        %autorelease
Summary:        Proton API client for Go
License:        MIT
URL:            https://github.com/rclone/go-proton-api
#!RemoteAsset:  sha256:ac393ad186d2e1360ddfcc92878c748f6fcfd8c1529c333f6b9cce6882504407
Source0:        https://github.com/rclone/go-proton-api/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Preserve pointer-valued API errors for errors.As callers.
Patch2000:      2000-preserve-pointer-api-errors-when-wrapping.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Masterminds/semver/v3)
BuildRequires:  go(github.com/ProtonMail/bcrypt)
BuildRequires:  go(github.com/ProtonMail/gluon)
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/ProtonMail/go-crypto/openpgp)
BuildRequires:  go(github.com/ProtonMail/go-crypto/openpgp/packet)
BuildRequires:  go(github.com/ProtonMail/go-srp)
BuildRequires:  go(github.com/ProtonMail/gopenpgp/v3)
BuildRequires:  go(github.com/PuerkitoBio/goquery)
BuildRequires:  go(github.com/andybalholm/cascadia)
BuildRequires:  go(github.com/bradenaw/juniper)
BuildRequires:  go(github.com/cloudflare/circl)
BuildRequires:  go(github.com/cpuguy83/go-md2man/v2)
BuildRequires:  go(github.com/cronokirby/saferith)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/emersion/go-message)
BuildRequires:  go(github.com/emersion/go-vcard)
BuildRequires:  go(github.com/gabriel-vasile/mimetype)
BuildRequires:  go(github.com/gin-contrib/sse)
BuildRequires:  go(github.com/gin-gonic/gin)
BuildRequires:  go(github.com/go-playground/locales)
BuildRequires:  go(github.com/go-playground/universal-translator)
BuildRequires:  go(github.com/go-playground/validator/v10)
BuildRequires:  go(github.com/go-resty/resty/v2)
BuildRequires:  go(github.com/goccy/go-json)
BuildRequires:  go(github.com/golang/protobuf)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/json-iterator/go)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/kr/text)
BuildRequires:  go(github.com/leodido/go-urn)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/modern-go/concurrent)
BuildRequires:  go(github.com/modern-go/reflect2)
BuildRequires:  go(github.com/pelletier/go-toml/v2)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/rogpeppe/go-internal)
BuildRequires:  go(github.com/russross/blackfriday/v2)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/twitchyliquid64/golang-asm)
BuildRequires:  go(github.com/ugorji/go/codec)
BuildRequires:  go(github.com/urfave/cli/v2)
BuildRequires:  go(github.com/xrash/smetrics)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(golang.org/x/arch)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/exp/maps)
BuildRequires:  go(golang.org/x/exp/slices)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
This library provides Go clients for Proton account, mail, and storage
services, including authentication and request handling.

%files
%doc README.md
%license COPYING_NOTES.md LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
