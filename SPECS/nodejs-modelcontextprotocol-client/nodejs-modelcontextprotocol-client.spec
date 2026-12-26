# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-modelcontextprotocol-client
Version:        2.2.0
Release:        %autorelease
Summary:        Model Context Protocol implementation for TypeScript - Client package
License:        MIT
URL:            https://github.com/modelcontextprotocol/typescript-sdk
VCS:            git:https://github.com/modelcontextprotocol/typescript-sdk.git
#!RemoteAsset:  sha256:b855a051cec289c3afda2070765f317d214618becfd3d886b08528b9f5f54b6f
Source0:        https://registry.npmjs.org/@modelcontextprotocol/client/-/client-2.2.0.tgz
Provides:       npm(@modelcontextprotocol/client) = 2.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(cross-spawn) = 7.1.2
BuildRequires:  npm(eventsource) = 3.0.7
BuildRequires:  npm(eventsource-parser) = 3.1.1
BuildRequires:  npm(jose) = 6.3.1
BuildRequires:  npm(pkce-challenge) = 5.0.2
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@modelcontextprotocol/core) = 2.2.0
Requires:       npm(cross-spawn) = 7.1.2
Requires:       npm(eventsource) = 3.0.7
Requires:       npm(eventsource-parser) = 3.1.1
Requires:       npm(jose) = 6.3.1
Requires:       npm(pkce-challenge) = 5.0.2
Requires:       npm(zod) = 4.6.6
Requires:       npm(@modelcontextprotocol/core) = 2.2.0

%description
Model Context Protocol implementation for TypeScript - Client package

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@modelcontextprotocol
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@modelcontextprotocol/client/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@modelcontextprotocol/client/package.json

%files
%{_prefix}/lib/node_modules/@modelcontextprotocol/client

%changelog
%autochangelog
