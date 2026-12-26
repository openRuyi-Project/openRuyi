# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-types-node
Version:        26.6.12
Release:        %autorelease
Summary:        TypeScript definitions for node
License:        MIT
URL:            https://github.com/DefinitelyTyped/DefinitelyTyped
VCS:            git:https://github.com/DefinitelyTyped/DefinitelyTyped.git
#!RemoteAsset:  sha256:ada1c053fd053ad2a574d6632b5b96a78f1f8f25fa0f5dc418dcdc3d9ba3ba9b
Source0:        https://registry.npmjs.org/@types/node/-/node-26.6.12.tgz
Provides:       npm(@types/node) = 26.6.12
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(undici-types) = 8.9.0
Requires:       npm(undici-types) = 8.9.0

%description
TypeScript definitions for node

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@types
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@types/node/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@types/node/package.json

%files
%{_prefix}/lib/node_modules/@types/node

%changelog
%autochangelog
