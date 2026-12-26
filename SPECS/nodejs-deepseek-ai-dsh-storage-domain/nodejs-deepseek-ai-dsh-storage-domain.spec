# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-storage-domain
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Domain data form (ctx.storage.domain): schema-validated, event-emitting KV domains over storage backends for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:c10c93c77c56924616f6954e45affe63a48ca90d63e6b8ae0214d2674cf4939e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-storage-domain/-/dsh-storage-domain-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-storage-domain) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-storage) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-storage) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Domain data form (ctx.storage.domain): schema-validated, event-emitting KV domains over storage backends for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-storage-domain/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-storage-domain/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-storage-domain

%changelog
%autochangelog
