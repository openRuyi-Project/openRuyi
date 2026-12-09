# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           minisign
%define go_import_path  aead.dev/minisign

Name:           go-aead-dev-minisign
Version:        0.3.0
Release:        %autorelease
Summary:        A dead simple tool to sign files and verify digital signatures.
License:        MIT
URL:            https://github.com/aead/minisign
#!RemoteAsset:  sha256:520c18bde521c37ac73c8e53190aa8bdac299ae9af0c4624d0a6ca198785a739
Source0:        https://github.com/aead/minisign/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)

%description
minisign is a dead simple tool to sign files and verify signatures.

%files
%license LICENSE*
%doc README*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
