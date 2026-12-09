# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           golang-lru
%define go_import_path  github.com/hashicorp/golang-lru

Name:           go-github-hashicorp-golang-lru
# v2 uses the /v2 import path and is packaged separately.
Version:        1.0.2
Release:        %autorelease
Summary:        Golang LRU cache
License:        MPL-2.0
URL:            https://github.com/hashicorp/golang-lru
#!RemoteAsset:  sha256:c26d2390e5cfc6f2d39c3d081b6ed35b0a52caf4066bf3a85624a25367d29173
Source0:        https://github.com/hashicorp/golang-lru/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
This provides the lru package which implements a fixed-size thread safe
LRU cache. It is based on the cache in Groupcache.

%files
%license LICENSE*
%doc README*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
