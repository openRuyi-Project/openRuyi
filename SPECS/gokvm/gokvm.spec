# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gokvm
%define go_import_path  github.com/bobuhiro11/gokvm
%define commit_id       f53faca69d2817a81fcbda24806ae4b797ce29d6

Name:           gokvm
Version:        0+git20261201.f53faca
Release:        %autorelease
Summary:        Experimental Go hypervisor using Linux KVM
License:        MIT
URL:            https://github.com/bobuhiro11/gokvm
#!RemoteAsset:  sha256:a54b6f2b582cbb46919e33bcf5007b91b840882b62bba171402cf09fc527916b
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
# Upstream's KVM register layout, CPUID assembly and release target are x86-64.
ExclusiveArch:  x86_64
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/alecthomas/kong)
BuildRequires:  go(golang.org/x/arch)
BuildRequires:  go(golang.org/x/sys)

%description
Gokvm boots Linux guests with KVM acceleration and emulates serial,
virtio network and block devices on x86-64 Linux systems.

%package     -n go-github-bobuhiro11-gokvm
Summary:        Go source for gokvm
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/alecthomas/kong)
Requires:       go(golang.org/x/arch)
Requires:       go(golang.org/x/sys)

%description -n go-github-bobuhiro11-gokvm
This package provides the KVM interface and virtual machine libraries
used by gokvm on x86-64 Linux.

%install -a
rm -f gokvm
%buildsystem_golangmodules_install

%check -p
%{buildroot}%{_bindir}/gokvm --help

%files
%doc README.md
%license LICENSE
%{_bindir}/gokvm

%files -n go-github-bobuhiro11-gokvm
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
