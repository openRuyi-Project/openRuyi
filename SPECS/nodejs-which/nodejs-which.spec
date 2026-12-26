# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-which
Version:        2.0.2
Release:        %autorelease
Summary:        Like which(1) unix command. Find the first instance of an executable in the PATH.
License:        ISC
URL:            https://github.com/isaacs/node-which
VCS:            git:https://github.com/isaacs/node-which.git
#!RemoteAsset:  sha256:2f40e5f0780e2d67afed64c34ee1ca00d4292c0962f1c1fb9df9b91102d4db20
Source0:        https://registry.npmjs.org/which/-/which-2.0.2.tgz
Provides:       npm(which) = 2.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(isexe) = 2.0.0
Requires:       npm(isexe) = 2.0.0

%description
Like which(1) unix command. Find the first instance of an executable in the PATH.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/which/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/which/package.json

%files
%{_prefix}/lib/node_modules/which

%changelog
%autochangelog
