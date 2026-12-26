# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-liveshare
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Opt-in LiveShare host bundle: share a Session through a separate Relay at the view or bounded-write tier, with forking and attachment uploads as independent switches
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:9c8771a1c1a08099b2e9a457001bf77bc284651ccc22afe492a86771c66a62e2
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-liveshare/-/dsh-experimental-liveshare-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-liveshare) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-liveshare-protocol) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-http-proxy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(undici) = 8.12.4
BuildRequires:  npm(ws) = 8.21.3
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-scope) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-liveshare-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-http-proxy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(undici) = 8.12.4
Requires:       npm(ws) = 8.21.3
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-scope) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5

%description
Opt-in LiveShare host bundle: share a Session through a separate Relay at the view or bounded-write tier, with forking and attachment uploads as independent switches

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-liveshare/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-liveshare/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-liveshare

%changelog
%autochangelog
