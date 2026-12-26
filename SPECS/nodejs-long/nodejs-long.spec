# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-long
Version:        5.3.2
Release:        %autorelease
Summary:        A Long class for representing a 64-bit two's-complement integer value.
License:        Apache-2.0
URL:            https://github.com/dcodeIO/long.js
VCS:            git:https://github.com/dcodeIO/long.js.git
#!RemoteAsset:  sha256:c6aed0f8e247c0458562405f315f6cce8bd74b6477a1c972dcbbd21591369f68
Source0:        https://registry.npmjs.org/long/-/long-5.3.2.tgz
Provides:       npm(long) = 5.3.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A Long class for representing a 64-bit two's-complement integer value.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/long/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/long/package.json

%files
%{_prefix}/lib/node_modules/long

%changelog
%autochangelog
