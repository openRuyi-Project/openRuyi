# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fastfetch
Version:        2.72.0
Release:        %autorelease
Summary:        Display system information in a stylized manner
License:        MIT
URL:            https://github.com/fastfetch-cli/fastfetch
#!RemoteAsset:  sha256:7d5964e7e91a2bc04725cf8fb7f4b0481d528e797dbf2ef60a095cc1b82123e7
Source:         https://github.com/fastfetch-cli/fastfetch/archive/refs/tags/%{version}.tar.gz
BuildSystem:    cmake

# TODO: Add package yyjson.
# BuildOption(conf): -DENABLE_SYSTEM_YYJSON=ON
BuildOption(conf):  -DBUILD_FLASHFETCH=OFF
BuildOption(conf):  -DBUILD_TESTS=ON
BuildOption(conf):  -DINSTALL_LICENSE=OFF

BuildRequires:  pkg-config
BuildRequires:  python3
BuildRequires:  cmake

%description
Fastfetch is a tool for fetching system information and displaying it in
a stylized way.  Fastfetch displays this information next to a logo of the
system distribution, akin to many similar tools.

%files
%doc README.md
%license LICENSE
%{_bindir}/fastfetch
%{_datadir}/fastfetch/*
%{_datadir}/bash-completion/completions/fastfetch
%{_datadir}/fish/vendor_completions.d/fastfetch.fish
%{_datadir}/zsh/site-functions/_fastfetch
%{_mandir}/man1/fastfetch.1*

%changelog
%autochangelog
