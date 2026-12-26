# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-lru-cache
Version:        11.6.6
Release:        %autorelease
Summary:        A cache object that deletes the least-recently-used items.
License:        BlueOak-1.0.0
URL:            ssh://git@github.com/isaacs/node-lru-cache
VCS:            git:ssh://git@github.com/isaacs/node-lru-cache.git
#!RemoteAsset:  sha256:9413572a0fe566ce6068e57f0be0406fd9a3c3ddd02955c23a4be79333adfd85
Source0:        https://registry.npmjs.org/lru-cache/-/lru-cache-11.6.6.tgz
Provides:       npm(lru-cache) = 11.6.6
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A cache object that deletes the least-recently-used items.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/lru-cache/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/lru-cache/package.json

%files
%{_prefix}/lib/node_modules/lru-cache

%changelog
%autochangelog
