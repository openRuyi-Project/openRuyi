# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-oidc
%define go_import_path  github.com/coreos/go-oidc

Name:           go-github-coreos-go-oidc
# Correct the legacy import path, previously populated with incompatible v3.
Epoch:          1
Version:        2.5.0
Release:        %autorelease
Summary:        A Go OpenID Connect client.
License:        Apache-2.0
URL:            https://github.com/coreos/go-oidc
#!RemoteAsset:  sha256:5e22ef2a423b111daee375ba32953e541f3edb98044c4a98322a84fffa34fd88
Source0:        https://github.com/coreos/go-oidc/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/pquerna/cachecontrol)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(gopkg.in/go-jose/go-jose.v2)

Provides:       go(github.com/coreos/go-oidc) = %{version}

Requires:       go(github.com/pquerna/cachecontrol)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/oauth2)
Requires:       go(gopkg.in/go-jose/go-jose.v2)

%description
OpenID Connect support for Go

This package enables OpenID Connect support for the golang.org/x/oauth2
(https://godoc.org/golang.org/x/oauth2) package.

%files
%doc README*
%license LICENSE*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
