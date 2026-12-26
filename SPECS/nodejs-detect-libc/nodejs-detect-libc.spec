# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-detect-libc
Version:        2.1.2
Release:        %autorelease
Summary:        Node.js module to detect the C standard library (libc) implementation family and version
License:        Apache-2.0
URL:            https://github.com/lovell/detect-libc
VCS:            git:https://github.com/lovell/detect-libc.git
#!RemoteAsset:  sha256:1f0de0b7f0e553b9ff4f1ae45b4bd3553da78ea955b6787c746018b6511b8954
Source0:        https://registry.npmjs.org/detect-libc/-/detect-libc-2.1.2.tgz
Provides:       npm(detect-libc) = 2.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Node.js module to detect the C standard library (libc) implementation family and version

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/detect-libc/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/detect-libc/package.json

%files
%{_prefix}/lib/node_modules/detect-libc

%changelog
%autochangelog
