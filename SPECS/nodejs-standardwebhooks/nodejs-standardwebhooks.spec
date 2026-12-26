# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-standardwebhooks
Version:        1.4.2
Release:        %autorelease
Summary:        Standard Webhooks for TypeScript
License:        MIT
URL:            https://github.com/standard-webhooks/standard-webhooks
VCS:            git:https://github.com/standard-webhooks/standard-webhooks.git
#!RemoteAsset:  sha256:5f24fa7195ae7759e14505472630fdb2f345574c08df336340f74a4bda9381e6
Source0:        https://registry.npmjs.org/standardwebhooks/-/standardwebhooks-1.4.2.tgz
Provides:       npm(standardwebhooks) = 1.4.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Standard Webhooks for TypeScript

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/standardwebhooks/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/standardwebhooks/package.json

%files
%{_prefix}/lib/node_modules/standardwebhooks

%changelog
%autochangelog
