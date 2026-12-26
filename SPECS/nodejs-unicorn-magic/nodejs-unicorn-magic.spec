# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-unicorn-magic
Version:        0.3.0
Release:        %autorelease
Summary:        Some useful utilities I often need
License:        MIT
URL:            sindresorhus/unicorn-magic
VCS:            git:sindresorhus/unicorn-magic.git
#!RemoteAsset:  sha256:254a3e8d22671c315feaf8f5a8a4542c641fdad6900acff8a5ef77b74bf710b6
Source0:        https://registry.npmjs.org/unicorn-magic/-/unicorn-magic-0.3.0.tgz
Provides:       npm(unicorn-magic) = 0.3.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Some useful utilities I often need

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/unicorn-magic/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/unicorn-magic/package.json

%files
%{_prefix}/lib/node_modules/unicorn-magic

%changelog
%autochangelog
