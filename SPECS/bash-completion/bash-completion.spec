# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           bash-completion
Version:        2.18.0
Release:        %autorelease
Summary:        Programmable completion for Bash
License:        GPL-2.0-or-later
URL:            https://github.com/scop/bash-completion
#!RemoteAsset:  sha256:88bcf85124f77f74f2f2f8bcd16ac4382d807a827ede742a64940c7116aea33f
Source0:        https://github.com/scop/bash-completion/releases/download/%{version}/%{name}-%{version}.tar.xz
BuildArch:      noarch
BuildSystem:    autotools

BuildRequires:  automake
BuildRequires:  make

Requires:       bash

%description
bash-completion is a collection of shell functions that take advantage
of the programmable completion feature of bash.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%install -a
mkdir -p %{buildroot}%{_sysconfdir}/bash_completion.d

%files
%doc AUTHORS CHANGELOG.md CONTRIBUTING.md README.md
%doc doc/configuration.md doc/styleguide.md
%license COPYING
%config(noreplace) %{_sysconfdir}/profile.d/bash_completion.sh
%dir %{_sysconfdir}/bash_completion.d
%{_datadir}/bash-completion/

%files devel
%{_datadir}/cmake/
%{_datadir}/pkgconfig/bash-completion.pc

%changelog
%autochangelog
