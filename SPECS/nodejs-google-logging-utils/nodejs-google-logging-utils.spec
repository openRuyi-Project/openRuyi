# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-google-logging-utils
Version:        1.1.3
Release:        %autorelease
Summary:        A debug logger package for other Google libraries
License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-node-core
VCS:            git:https://github.com/googleapis/google-cloud-node-core.git
#!RemoteAsset:  sha256:4a404e60f2db81f87aba10a877d54222d21a40943740a0b53e1687bcaa39520f
Source0:        https://registry.npmjs.org/google-logging-utils/-/google-logging-utils-1.1.3.tgz
Provides:       npm(google-logging-utils) = 1.1.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A debug logger package for other Google libraries

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/google-logging-utils/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/google-logging-utils/package.json

%files
%{_prefix}/lib/node_modules/google-logging-utils

%changelog
%autochangelog
