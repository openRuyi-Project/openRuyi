# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-zod
Version:        4.6.6
Release:        %autorelease
Summary:        TypeScript-first schema declaration and validation library with static type inference
License:        MIT
URL:            https://github.com/colinhacks/zod
VCS:            git:https://github.com/colinhacks/zod.git
#!RemoteAsset:  sha256:9c3db9e6985a2c992b583e2bf07ac803f89eb8fcdded750c362824c454d2e16d
Source0:        https://registry.npmjs.org/zod/-/zod-4.6.6.tgz
Provides:       npm(zod) = 4.6.6
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
TypeScript-first schema declaration and validation library with static type inference

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/zod/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/zod/package.json

%files
%{_prefix}/lib/node_modules/zod

%changelog
%autochangelog
