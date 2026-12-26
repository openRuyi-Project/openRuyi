# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-mimic-response
Version:        4.0.0
Release:        %autorelease
Summary:        Mimic a Node.js HTTP response stream
License:        MIT
URL:            sindresorhus/mimic-response
VCS:            git:sindresorhus/mimic-response.git
#!RemoteAsset:  sha256:1eea3d4ad3a63c498be82f8f8135a4ff90c07d8988f1e4c6454e665431ed0364
Source0:        https://registry.npmjs.org/mimic-response/-/mimic-response-4.0.0.tgz
Provides:       npm(mimic-response) = 4.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Mimic a Node.js HTTP response stream

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/mimic-response/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/mimic-response/package.json

%files
%{_prefix}/lib/node_modules/mimic-response

%changelog
%autochangelog
