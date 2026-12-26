# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-statuses
Version:        2.0.2
Release:        %autorelease
Summary:        HTTP status utility
License:        MIT
URL:            jshttp/statuses
VCS:            git:jshttp/statuses.git
#!RemoteAsset:  sha256:14fec6bf88ffe67fe1b05617172cfbce11d670582114368ecb9efb2ac8474d35
Source0:        https://registry.npmjs.org/statuses/-/statuses-2.0.2.tgz
Provides:       npm(statuses) = 2.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
HTTP status utility

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/statuses/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/statuses/package.json

%files
%{_prefix}/lib/node_modules/statuses

%changelog
%autochangelog
