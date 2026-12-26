# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-cacheable-lookup
Version:        7.0.0
Release:        %autorelease
Summary:        A cacheable dns.lookup(…) that respects TTL
License:        MIT
URL:            https://github.com/szmarczak/cacheable-lookup
VCS:            git:https://github.com/szmarczak/cacheable-lookup.git
#!RemoteAsset:  sha256:898f3f58d0717d3fb5c896fdb00da060c6b52430e95fa07ae5e7669eee4525dd
Source0:        https://registry.npmjs.org/cacheable-lookup/-/cacheable-lookup-7.0.0.tgz
Provides:       npm(cacheable-lookup) = 7.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A cacheable dns.lookup(…) that respects TTL

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/cacheable-lookup/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/cacheable-lookup/package.json

%files
%{_prefix}/lib/node_modules/cacheable-lookup

%changelog
%autochangelog
